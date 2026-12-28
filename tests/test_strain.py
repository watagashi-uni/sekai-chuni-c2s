"""tools/strain.py on charts made up here: 120 BPM, so a measure is 2 s and 1/16 is 0.125 s."""
import contextlib
import io
import math
import random
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'examples')]
import strain   # noqa: E402
from c2s import RES, Chart, Line, Long, Note, load_pjsk, save_c2s   # noqa: E402
from demo import Score, demo   # noqa: E402
from fingers import Performance, Touch, perform   # noqa: E402

S16, S32 = RES // 16, RES // 32


def chart(notes=(), longs=(), lines=(), bpm=120.0, sfl=()):
    c = Chart(bpms=[(0, bpm)], mets=[(0, 4, 4)], sfl=list(sfl))
    c.notes, c.longs, c.lines = list(notes), list(longs), list(lines)
    return c.sort()


def taps(step, *cells, width=4, start=RES, kind='TAP', air=''): return [Note(kind, start + k * step, c, width, air=air) for k, c in enumerate(cells)]
def hold(a, b, cell, width=3): return Long('HLD', [(a, cell, width, True), (b, cell, width, True)])
def slide(*points): return Long('SLD', [(t, c, w, True) for t, c, w in points])
def numbers(c, perf=None): return strain.features(c, perf or perform(c))
def events(c): return strain.costs(c, perform(c))
def total(c, curve, perf=None): return sum(e[2][curve] for e in strain.costs(c, perf or perform(c)))


def played(c, hands, holding=''):
    """The notes of a chart by the hands named in order, over and over, and its long ones."""
    touches = [Touch(n.tick, n.tick, n.cell, n.width, n.kind, 'LR'.index(hands[k % len(hands)]), (2,), n.air, source=n) for k, n in enumerate(c.notes)]
    for l, h in zip(c.longs, holding, strict=True):
        touches.append(Touch(l.tick, l.last, *l.points[0][1:3], l.kind, 'LR'.index(h), (2,), held=[(l.tick, 'LR'.index(h), (2,))], source=l))
    return Performance(sorted(touches, key=lambda x: (x.tick, x.cell)), [], [], [])


def some(seed, notes=80):
    """A chart of random keys, long notes and AIRs: not one a person would write."""
    r = random.Random(seed)
    out, longs, t = [], [], RES
    for _ in range(notes):
        w = r.choice((1, 2, 3, 4, 8, 16))
        out.append(Note(r.choice(('TAP', 'CHR', 'FLK')), t, r.randrange(17 - w), w, air=r.choice(('', '', '', 'AIR', 'ADW'))))
        if r.random() < 0.2: longs.append(slide((t, r.randrange(12), 3), (t + 48, r.randrange(12), 4), (t + 96, r.randrange(12), 3)))
        if r.random() < 0.1: longs.append(hold(t, t + r.choice((6, 48, 144)), r.randrange(13)))
        t += r.choice((6, 16, 24, 48, 96))
    return chart(out, longs, [Line('TAP', [(RES, 4, 4, 5.0, False), (2 * RES, 8, 4, 5.0, True)])], sfl=[(RES, 96, 0.0), (2 * RES, 96, 2.0)])


class Numbers(unittest.TestCase):
    def test_every_chart_gives_the_same_names_and_finite_numbers(self):
        names = set(numbers(chart()))
        self.assertTrue(60 <= len(names) <= 150)
        odd = [chart(), chart(taps(1, 4)), chart(taps(S16, 0, 2, 0, 2, 0)), chart([], [hold(RES, 2 * RES, 0)]), chart([Note('AIR', RES, 4, 4, air='AIR')]), chart(taps(0, 0, 4, 8, 12)),
            chart(taps(S16, *(0, 12) * 8), bpm=20.0), chart(taps(1, *(4,) * 20)), Chart(bpms=[(0, 120.0), (400, 1.0), (401, 9999.0)], mets=[(0, 4, 4)], notes=taps(S16, *(0, 12) * 8)),
            load_pjsk_demo()] + [some(k) for k in range(6)]
        for c in odd:
            got = numbers(c)
            self.assertEqual(set(got), names)
            self.assertEqual([k for k, v in got.items() if not (isinstance(v, float) and math.isfinite(v))], [])

    def test_faster_is_harder(self):
        cells = (0, 8, 4, 12) * 24
        got = [numbers(chart(taps(step, *cells)))['level'] for step in (RES // 4, RES // 8, S16)]
        self.assertEqual(got, sorted(got))
        self.assertGreater(got[2], got[0] + 1)

    def levels(self, cells, hands, bpms, kind='TAP', width=4):
        """Of 1/16 for 40 s at each tempo."""
        out = []
        for bpm in bpms:
            n = round(40 * bpm / 15)
            c = chart(taps(S16, *(cells * (n // len(cells) + 1))[:n], kind=kind, width=width), bpm=float(bpm))
            out.append(numbers(c, played(c, hands))['level'])
        return out

    def test_speeding_up_never_makes_it_easier(self):
        """From 160 to 300 BPM, 94 to 50 ms: past 4 frames nothing falls."""
        r = random.Random(4)
        ways = {   # cells, over and over, and the hands
            'jack, one hand': ((6,), 'R'), 'jack, hands in turn': ((6,), 'LR'), 'jacks on two places': ((2,) * 8 + (10,) * 8, 'L' * 8 + 'R' * 8), 'trill': ((3, 9), 'LR'), 'trill, one hand': ((8, 12), 'R'),
            'stair': ((0, 3, 6, 9, 12, 9, 6, 3), 'LLRRRRLL'), 'stairs one way': ((0, 4, 8, 12), 'LLRR'), 'sweeps': ((0, 4, 8, 12), 'LLLLRRRR'), 'stream': (tuple(r.randrange(5) + 8 * (k % 2) for k in range(64)), 'LR')}
        for name, (cells, hands) in ways.items():
            level = self.levels(cells, hands, range(160, 301, 10))
            self.assertGreater(min(b - max(level[:k + 1]) for k, b in enumerate(level[1:])), -0.05, (name, [round(x, 2) for x in level]))

    def test_nor_do_rubs_and_sweeps_begin_at_a_cliff(self):
        slide = tuple(range(0, 14, 2))
        for cells, kind, width, times in (((6,), 'FLK', 4, (220, 100)), (slide, 'FLK', 2, (180, 90)), (slide, 'TAP', 2, (90, 35)), ((4,), 'TAP', 8, (90, 40))):
            level = self.levels(cells, 'R', [15000 / ms for ms in range(*times, -4)], kind, width)
            self.assertLess(max(abs(b - a) for a, b in zip(level, level[1:])), 0.5, (kind, width, [round(x, 2) for x in level]))   # (each 4 ms closer)

    def test_left_and_right_are_alike(self):
        r = random.Random(3)
        cells = [r.choice((0, 2, 4, 8, 10, 12)) for _ in range(80)]
        a, b = (numbers(chart(taps(S16, *x)))['level'] for x in (cells, [12 - c for c in cells]))
        self.assertAlmostEqual(a, b, delta=0.15)

    def test_no_number_asks_which_finger_it_was(self):
        for c in (some(1), some(2)):
            perf = perform(c)
            before = strain.features(c, perf)
            for x in perf.touches: x.fingers = tuple(6 - f for f in x.fingers)
            self.assertEqual(strain.features(c, perf), before)

    def test_an_end_that_is_harder_than_the_rest_shows(self):
        calm = taps(RES // 4, *(0, 12) * 30)
        c = chart(calm + taps(S16, *(0, 8, 4, 12) * 32, start=calm[-1].tick + RES))
        got = numbers(c)
        self.assertGreater(got['level ending'], got['level'] + 0.5)
        self.assertGreater(got['ending'], 1.5)
        self.assertGreater(got['level best 5 s'], got['level 50'])

    def test_counts(self):
        got = numbers(chart(taps(RES // 4, *(0, 12) * 20, width=2) + taps(RES // 4, *(0,) * 20, width=16, kind='CHR', start=20 * RES), [hold(12 * RES, 14 * RES, 4)]))
        self.assertAlmostEqual(got['width 2'], 40 / 61); self.assertAlmostEqual(got['width 14'], 20 / 61); self.assertAlmostEqual(got['CHR'], 20 / 61)
        self.assertAlmostEqual(got['held'] * got['seconds'], 4.0, places=2)
        self.assertEqual(got['tempo'], 120.0)
        self.assertAlmostEqual(got['gap 50'], 0.5)


    def test_long_notes_and_rests(self):
        c = chart(taps(RES // 4, *(12,) * 40), [hold(3 * RES, 4 * RES, 0), hold(3 * RES, 4 * RES, 4), slide((6 * RES, 0, 4), (7 * RES, 8, 4), (8 * RES, 2, 4))])
        one, two = (numbers(c, played(c, 'R', by)) for by in ('LLL', 'LRL'))
        self.assertAlmostEqual(one['held two'] * one['seconds'], 2); self.assertEqual(two['held two'], 0)   # by one hand, or one by each
        self.assertAlmostEqual(one['held'], two['held'])
        self.assertAlmostEqual(one['slide travel'] * one['seconds'] / 60, 14)
        self.assertEqual(one['rest'], 0)
        rested = numbers(chart(taps(RES // 4, *(12,) * 40) + taps(RES // 4, *(12,) * 40, start=12 * RES)))
        self.assertAlmostEqual(rested['rest'] * rested['seconds'], 2.5)

    def test_peaks_are_of_one_hand(self):
        c = chart(taps(S16, *(4,) * 64))
        one, both = (numbers(c, played(c, by))['press peak'] for by in ('R', 'LR'))
        self.assertGreater(one, 1.5 * both)
        busy, slow = taps(S16, *(4,) * 64), taps(RES // 2, *(12,) * 8, start=RES + 12)
        c, d = chart(busy), chart(sorted(busy + slow, key=lambda n: n.tick))
        beside = played(d, 'R')
        for x in beside.touches: x.hand = 1 if x.cell == 4 else 0
        self.assertAlmostEqual(numbers(d, beside)['press peak'], one, delta=0.03 * one)   # each hand's own, whatever the other does


class Costs(unittest.TestCase):
    def test_rubbing_and_sweeping_are_not_striking(self):
        run = lambda step, cells, kind='TAP', width=4: strain.gestures([(k * step, c, c + width, kind) for k, c in enumerate(cells)])
        what = lambda *a, **k: {(g, x > 0.9) for g, x in run(*a, **k)[1:]}
        self.assertEqual(what(0.045, [4] * 8, width=8), {('rub', True)})     # by both hands
        self.assertEqual(what(0.045, [4] * 8), {('', False)})
        self.assertEqual(what(0.10, [4] * 8, 'FLK'), {('rub', True)})
        self.assertEqual(what(0.26, [4] * 8, 'FLK'), {('', False)})
        self.assertEqual(what(0.04, range(0, 12, 2), width=2), {('sweep', True)})
        self.assertEqual(what(0.10, range(0, 12, 2), width=2), {('', False)})
        self.assertEqual(what(0.04, (0, 8) * 4), {('', False)})
        self.assertEqual(what(0.04, (0, 2, 4), width=2), {('', False)})      # too short
        half = [x for _, x in run(0.06, range(0, 12, 2), width=2)][1:]
        self.assertTrue(all(0.3 < x < 0.7 for x in half), half)              # neither one nor the other
        slow, fast = chart(taps(S16, *(4,) * 16)), chart(taps(16, *(4,) * 16, kind='FLK'))
        self.assertGreater(total(slow, 'press'), 2 * total(fast, 'press'))
        self.assertEqual((total(slow, 'run'), total(fast, 'run')), (0, 1))

    def test_what_no_hand_can_strike_one_by_one_is_one_motion(self):
        def costs(step, *cells, width=6, by='R'):   # (step: ticks of 5.2 ms)
            c = chart(taps(step, *cells, width=width))
            perf = played(c, by)
            return total(c, 'press', perf), total(c, 'alt', perf) + total(c, 'jack', perf)
        most = strain.pace(strain.FAST)
        for cells in ((0, 5, 10), (10, 5, 0), (4, 4, 4), (0, 6)):
            n, step = len(cells) - 1, 5 * 384 / 1000 / 2
            press, fast = costs(5, *cells)                                   # 26 ms from one to the next
            self.assertAlmostEqual(press, 1 + n * 0.026 / strain.FAST, delta=0.02)
            self.assertAlmostEqual(fast, n * most * 0.026 / strain.FAST, delta=0.1)
        for cells in ((0, 10, 0), (0, 5, 0)):                                # over a gap, or back again: no such motion
            self.assertGreater(costs(5, *cells)[1], 1.3 * most)
        self.assertEqual(costs(5, 0, 5, by='LR')[0], 2)                      # a hand each

    def test_flicks_on_the_end_of_a_strike_land_with_it(self):
        """A hand that comes down after an AIR, and two flicks 20 ms apart that it takes along: one landing, not three."""
        up = [Note('TAP', RES, 0, 4, air='AIR')]
        down = [Note('TAP', RES + 24, 0, 4)]
        grace = [Note('FLK', RES + 24 + 4 * k, 3 * k, 3) for k in (1, 2)]
        one, all_ = (total(c, 'land', replace(played(c, 'L'), lifts=[(RES, 0)])) for c in (chart(up + down), chart(up + down + grace)))
        self.assertGreater(one, 0.1)
        self.assertLess(all_, 1.8 * one)
        off = [Note('TAP', RES + 5, 0, 4)]   # and off the grid
        one, all_ = (total(c, 'odd', played(c, 'L')) for c in (chart(off), chart(off + [Note('FLK', RES + 5 + 4 * k, 3 * k, 3) for k in (1, 2)])))
        self.assertEqual(one, 1); self.assertLess(all_, 2)

    def test_a_second_of_it_costs_the_same_however_fast(self):
        def second(step, curve, cells=(4,)):
            c = chart(taps(step, *cells * (960 // step // len(cells))))
            return total(c, curve, played(c, 'R')) / c.seconds(960)
        for curve in ('jack', 'column', 'press'):
            a, b, d = (second(step, curve) for step in (12, 10, 8))          # 62, 52 and 42 ms
            self.assertAlmostEqual(a / b, 1, delta=0.03); self.assertAlmostEqual(a / d, 1, delta=0.03)

    def test_a_key_beside_that_is_due_soon_is_a_risk(self):
        risk = lambda *xs: strain.risks([(s, a, a + w, ex) for s, a, w, ex in xs], [('', 0.0)] * len(xs))[0]
        self.assertGreater(risk((0, 4, 2, False), (0.07, 6, 2, False))[0], 0.9)
        self.assertGreater(risk((0, 4, 2, False), (0.07, 6, 2, False))[1], risk((0, 4, 2, False), (0.07, 8, 2, False))[1])
        nothing = (0.0, 0.0)
        self.assertEqual(risk((0, 4, 8, False), (0.07, 0, 4, True)), nothing)             # an ExTAP takes any touch
        self.assertEqual(risk((0, 4, 8, False), (0.15, 0, 4, False)), nothing)            # not due yet
        self.assertEqual(risk((0, 4, 8, False), (0.03, 0, 4, False)), nothing)            # JUSTICE CRITICAL all the same
        self.assertEqual(risk((0, 4, 7, False), (0.07, 14, 2, False))[0], 0)              # out of the way
        # one that a note between the two protects (判定保护): it counts from half the time between them
        self.assertEqual(risk((0, 4, 8, False), (0.02, 0, 2, False), (0.08, 0, 4, False))[0], 0)

    def test_a_risk_is_worse_the_faster_the_hand_and_a_flick_is_none(self):
        at = lambda step, kind='TAP': total(chart(taps(step, *(4, 6) * 12, width=2, kind=kind)), 'splash')
        self.assertEqual(at(S16), 0)                                                      # 0.125 s: not due yet
        self.assertGreater(at(16), 0)                                                     # 0.083 s
        self.assertEqual(at(16, 'FLK'), 0)
        slow = lambda gap: total(chart([n for k in range(8) for n in (Note('TAP', RES + k * gap, 4, 2), Note('TAP', RES + k * gap + 14, 6, 2))]), 'splash')
        self.assertGreater(slow(48), slow(96))

    def test_within_one_motion_there_is_no_risk(self):
        xs = [(0.05 * k, 2 * k, 2 * k + 2, False) for k in range(4)]
        apart, half, one = (strain.risks(xs, [(what, much)] * 4)[0] for what, much in (('', 0.0), ('sweep', 0.5), ('sweep', 1.0)))
        self.assertGreater(apart[0], 0.5); self.assertGreater(apart[1], one[1])
        self.assertAlmostEqual(half[0], apart[0] / 2); self.assertEqual(one[0], 0)
        self.assertEqual(strain.risks(xs, [('sweep', 1.0), ('rub', 1.0), ('', 0.0), ('', 0.0)])[0], apart)   # another motion

    def test_flicks_rubbed_on_one_place_are_hardly_a_column(self):
        for curve, cells, width in (('column', (4,), 4), ('broad', (4,), 8), ('shift', (0, 3, 6, 9), 4)):
            by_one = lambda c: total(c, curve, played(c, 'L'))   # (whoever would play it: only what it costs counts here)
            struck, rubbed = (by_one(chart(taps(16, *cells * 12, width=width, kind=kind))) for kind in ('TAP', 'FLK'))
            self.assertGreater(struck, 2 * rubbed, curve); self.assertGreater(rubbed, 0, curve)

    def test_fast_jacks_weigh_more_than_their_number(self):
        a, b = (chart(taps(step, *(4,) * 24, width=2)) for step in (RES // 8, S16))
        self.assertGreater(total(b, 'hammer') / total(b, 'jack'), 1.2 * total(a, 'hammer') / max(total(a, 'jack'), 1e-9))
        self.assertEqual(total(chart(taps(S16, *(0, 12) * 8)), 'hammer') > 0, total(chart(taps(S16, *(0, 12) * 8)), 'jack') > 0)

    def test_what_one_press_can_take_gets_no_harder(self):
        self.assertEqual(strain.pace(0.02), strain.pace(4 / 60))
        self.assertGreater(strain.pace(0.08), strain.pace(0.1))
        self.assertEqual(strain.pace(0.5), 0)

    def test_every_weight_is_in_the_level(self):
        mixed, cramped = some(3, 200), chart(taps(16, *(4, 6, 8, 6) * 40, width=2))
        played_ = [(c, played(c, 'LR', ('LR' * len(c.longs))[:len(c.longs)])) for c in (mixed, cramped)]
        played_[0][1].lifts.extend((x.tick, x.hand) for x in played_[0][1].touches if x.air == 'AIR')
        level = lambda k: numbers(*played_[k])['level']
        self.assertAlmostEqual(level(0), 15.7, delta=0.15)   # (far off: were WEIGHTS fitted anew with SLOPE and POWER?)
        whole = level(0), level(1)
        for k in strain.WEIGHTS:
            with mock.patch.dict(strain.WEIGHTS, {k: 0.0}): self.assertLess(level(k in ('close', 'splash')), whole[k in ('close', 'splash')] - 0.01, k)

    def test_what_kind_of_stroke_it_is(self):
        self.assertGreater(total(chart(taps(S16, *(0, 10) * 12)), 'steady'), 10)
        self.assertEqual(total(chart(taps(S16, 0, 0, 10, 10, 0, 0, 10, 10, 0, 0)), 'steady'), 0)
        self.assertGreater(total(chart(taps(S16, *(4,) * 12)), 'column'), 10)
        self.assertEqual(total(chart(taps(S16, *(4,) * 12)), 'broad'), 0)
        self.assertGreater(total(chart(taps(S16, *(4,) * 12, width=8)), 'broad'), 10)
        self.assertGreater(total(chart(taps(S16, *(3, 6) * 6)), 'shift'), 10)
        self.assertEqual(total(chart(taps(S16, *(0, 10) * 12)), 'column') + total(chart(taps(S16, *(0, 10) * 12)), 'shift'), 0)
        self.assertGreater(total(chart(taps(S16, *(0, 10) * 12)), 'exact'), 0)
        self.assertEqual(total(chart(taps(S16, *(0, 10) * 12, kind='CHR')), 'exact'), 0)

    def test_a_hand_that_holds_or_went_up(self):
        notes = taps(RES // 8, *(12,) * 8)
        self.assertEqual(total(chart(notes), 'hold'), 0)
        both = chart(notes + taps(RES // 8, *(0,) * 8), [hold(RES - 24, 3 * RES, 6)])
        self.assertGreaterEqual(total(both, 'hold'), 7)
        self.assertEqual(total(chart(notes, [hold(RES - 24, 3 * RES, 11, 5)]), 'over'), 8)
        up = chart(taps(S16, *(12,) * 6, air='AIR'))
        self.assertGreater(total(up, 'land'), 0)
        self.assertEqual(total(up, 'lift'), 6)
        self.assertEqual(total(chart(notes), 'land'), 0)

    def test_long_notes_that_turn(self):
        at = lambda *cells: chart([], [slide(*((RES + 96 * k, c, 4) for k, c in enumerate(cells)))])
        self.assertEqual((total(at(4, 4, 4), 'turn'), total(at(0, 6, 12), 'turn')), (0, 0))
        self.assertGreater(total(at(0, 12, 0, 12), 'turn'), 1)

    def test_a_pattern_that_comes_again_is_not_new(self):
        r = random.Random(5)
        cells = [r.choice((0, 3, 6, 9, 12)) for _ in range(16)]
        again, other = chart(taps(S16, *cells * 4)), chart(taps(S16, *(r.choice((0, 3, 6, 9, 12)) for _ in range(64))))
        self.assertLess(total(again, 'novel'), 25)
        self.assertGreater(total(other, 'novel'), 40)
        mirrored = chart(taps(S16, *cells, *(12 - c for c in cells)))
        self.assertLess(total(mirrored, 'novel'), 20)


class Drawing(unittest.TestCase):
    def setUp(self):
        calm = taps(RES // 4, *(0, 12) * 16)
        self.hard = calm[-1].tick + RES
        self.chart = chart(calm + taps(S16, *(0, 8, 4, 12) * 16, start=self.hard) + taps(RES // 4, *(0, 12) * 16, start=self.hard + 6 * RES))

    def test_curve(self):
        got = strain.curve(self.chart, perform(self.chart))
        times = [s for s, _ in got]
        self.assertTrue(all(abs(b - a - 0.5) < 1e-6 for a, b in zip(times, times[1:])))
        self.assertEqual(set(got[0][1]), {'level', 'left', 'right'})
        self.assertTrue(all(math.isfinite(v) for _, c in got for v in c.values()))
        peak = max(got, key=lambda x: x[1]['level'])[0]
        self.assertTrue(self.chart.seconds(self.hard) < peak < self.chart.seconds(self.hard + 5 * RES), peak)
        self.assertEqual(strain.curve(chart(), perform(chart())), [])

    def test_who_strikes_chords_with_one_hand_up_lifts_both(self):
        def ending(air, line=0):
            notes, lines = [], []
            for k, left in enumerate((True, False, True, True, False, True, False, False) * 2):
                t = RES + k * RES // 6
                notes += [Note('CHR', t, c, 4, air=air if (c < 8) == left else '') for c in ((0, 4, 12) if left else (0, 8, 12))]
                notes += [Note('TAP', t + RES // 12, c, 4) for c in (3, 9)]
                if line: lines.append(Line('CHR', [(t, 0 if left else 12, 4, 5.0, True), (t + line, 0 if left else 12, 4, 5.0, True)]))
            return chart(notes, lines=lines)
        def top(c): return max(x['level'] for _, x in strain.curve(c, perform(c)))
        def plain(c): return max(strain.level(math.hypot(a, b)) for _, a, b in strain.levels(strain.costs(c, perform(c)), 0.5))
        for c in (ending(''), chart(taps(S16, *(0, 8, 4, 12) * 16))): self.assertAlmostEqual(top(c), plain(c))
        once, twice = ending('AIR'), ending('AIR', RES // 6)
        self.assertGreater(top(once), plain(once) + 0.3)
        self.assertGreater(top(twice) - plain(twice), top(once) - plain(once) + 0.2)   # the line goes on over the chord: up again after it
        c = chart(once.notes + taps(S16, *(0, 8, 4, 12) * 16, start=6 * RES))
        a, b, x = strain.places(c, perform(c))[0]
        self.assertLess(a, 2 * RES)

    def test_the_hardest_place(self):
        a, b, x = strain.places(self.chart, perform(self.chart))[0]
        self.assertLess(a, self.hard + 2 * RES); self.assertGreater(b, self.hard)
        self.assertGreater(x, numbers(self.chart)['level'])
        self.assertEqual(strain.places(chart(), perform(chart())), [])

    def test_the_highest_point_of_the_curve_is_always_in_one(self):
        streams = [n for k in range(3) for n in taps(16, *(0, 8, 4, 12) * 30, start=RES + 10 * k * RES)]   # three of 10 s
        burst = taps(S32, *(3, 9) * 14, start=33 * RES)                                                      # and 1.7 s
        c = chart(streams + burst + taps(RES // 4, *(0, 12) * 16, start=36 * RES))
        perf = played(c, 'LR')
        top = max(x['level'] for _, x in strain.curve(c, perf, 0.25))
        got = strain.places(c, perf)
        self.assertEqual(len(got), 3)
        (a, b, x), *others = got
        self.assertTrue(33 * RES <= a < b <= 34 * RES, (a, b)); self.assertAlmostEqual(x, top)
        for a, b, x in others: self.assertTrue(a // RES % 10 in (1, 2) and c.seconds(b - a) > 6 and x < top)
        self.assertEqual([x for *_, x in got], sorted((x for *_, x in got), reverse=True))
        self.assertEqual(strain.places(c, perf, 1), got[:1])
        # the highest point in the second hardest stretch: the hardest is still the same, asked for one or for three
        steady, bumpy = taps(16, *(0, 8, 4, 12) * 28), taps(S16, *(0, 8, 4, 12) * 13, start=9 * RES)
        c = chart(steady + bumpy + taps(S32, *(3, 9) * 14, start=9 * RES + 52 * S16))
        perf = played(c, 'LR')
        one, two, *_ = strain.places(c, perf)
        peak = max(strain.curve(c, perf, 0.25), key=lambda x: x[1]['level'])[0]
        self.assertTrue(c.seconds(two[0]) < peak and not c.seconds(one[0]) <= peak <= c.seconds(one[1]), (one, two, peak))
        self.assertEqual(strain.places(c, perf, 1), [one])
        # a longer burst fills a stretch of its own, and nothing is added
        c = chart(streams + taps(S32, *(3, 9) * 64, start=33 * RES))
        perf = played(c, 'LR')
        self.assertTrue(all(c.seconds(b - a) > 6 for a, b, _ in strain.places(c, perf)))

    def test_the_command(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'made_up.c2s'
            save_c2s(self.chart, path)
            out = io.StringIO()
            argv, sys.argv = sys.argv, ['strain.py', '--numbers', str(path)]
            try:
                with contextlib.redirect_stdout(out): strain.main()
            finally: sys.argv = argv
        self.assertIn('hardest', out.getvalue()); self.assertIn('level best 5 s', out.getvalue())


def load_pjsk_demo():
    """The demo chart as draft.py turns it into a c2s."""
    import json
    from draft import draft
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / 'demo.json'
        path.write_text(json.dumps(demo()), encoding='utf-8')
        return draft(load_pjsk(path))[0]


if __name__ == '__main__':
    unittest.main()
