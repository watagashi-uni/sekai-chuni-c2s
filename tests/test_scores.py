"""tools/scores.py on charts made up here: only their raw numbers, as patterns.dimensions() gives them."""
import json
import math
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools')]
import scores   # noqa: E402
from patterns import HINTS, KINDS, RELIABLE   # noqa: E402
from scores import AXES, GROUPS, ITEMS, PLAYER_AXES, SLIGHT, TAGS, UNRATED, axes, fit, score, shown, tags, unusual   # noqa: E402

DIMENSIONS = [k for k in KINDS if k not in HINTS]
RARE, COMMON, FLAT = 'USAO', 'speed', 'move'   # most charts have none; all have it, the more the higher; no matter how high


def made_up(n=900, seed=1):
    """Charts from 12.0 to 15.4: every kind grows fourfold a level but FLAT, and four in five have no RARE."""
    r = random.Random(seed)
    rows = []
    for _ in range(n):
        c = round(12 + 3.45 * r.random() ** 1.3, 1)
        raw = {t: math.exp(r.gauss(4 + 1.4 * (c - 13.5) * (t != FLAT), 0.8)) for t in DIMENSIONS}
        raw[RARE] = math.exp(r.gauss(3.5, 0.8)) if r.random() < 0.2 else 0.0
        rows.append((c, raw))
    return rows


ROWS = made_up()
TABLE = fit(ROWS, RELIABLE)


def one(kind, x, constant=13.5, table=TABLE): return score({kind: x}, constant, table)[kind]
def average(xs): return sum(xs) / len(xs)


class Score(unittest.TestCase):
    def test_none_of_it_is_0_and_a_trace_1(self):
        for t in DIMENSIONS:
            self.assertEqual(one(t, 0)['score'], 0)
            self.assertEqual(score({}, 13.5, TABLE)[t], one(t, 0))
            self.assertEqual(one(t, 0.01)['score'], 1); self.assertEqual(one(t, SLIGHT * 0.99)['score'], 1)

    def test_spreads_evenly_over_the_charts_that_have_it(self):
        for t in (RARE, COMMON, FLAT):
            marks = [one(t, r[t], c)['score'] for c, r in ROWS if r[t] >= SLIGHT]
            for mark, above in ((20, 0.8), (50, 0.5), (80, 0.2), (95, 0.05)):
                self.assertAlmostEqual(average([m >= mark for m in marks]), above, delta=0.03, msg=(t, mark))

    def test_does_not_ask_for_the_constant(self):
        self.assertEqual(one(COMMON, 80, 12.3)['score'], one(COMMON, 80, 15.1)['score'])


class Relative(unittest.TestCase):
    def test_is_0_on_the_whole_at_every_level(self):
        for t in (RARE, COMMON, FLAT):
            for low in (12, 12.5, 13, 13.5, 14, 14.5, 15):
                marks = [one(t, r[t], c)['relative'] for c, r in ROWS if low <= c < low + 0.5]
                self.assertLess(abs(average(marks)), 3 * 29 / len(marks) ** 0.5, (t, low, len(marks)))

    def test_takes_the_level_out(self):
        for c in (12.2, 13, 14, 15.2): self.assertLess(abs(one(COMMON, math.exp(4 + 1.4 * (c - 13.5)), c)['relative']), 12, c)
        self.assertGreater(one(COMMON, 55, 12.5)['relative'], 35); self.assertLess(one(COMMON, 55, 14.5)['relative'], -35)

    def test_having_none_of_what_most_have_none_of_is_nothing_special(self):
        self.assertTrue(-15 < one(RARE, 0)['relative'] < 0)
        self.assertGreater(one(RARE, 2 * SLIGHT)['relative'], 28)
        self.assertLess(one(COMMON, 0)['relative'], -45)

    def test_a_trace_of_it_is_not_yet_much(self):
        self.assertLess(one(RARE, 0.2 * SLIGHT)['relative'], 10)

    def test_no_jumps_with_the_constant(self):
        for t in (RARE, COMMON, FLAT):
            for x in (0, 3, 12, 55, 300):
                marks = [one(t, x, 11.5 + k / 10)['relative'] for k in range(46)]
                self.assertLess(max(abs(a - b) for a, b in zip(marks, marks[1:])), 8, (t, x))

    def test_beyond_the_levels_it_is_that_of_the_last(self):
        self.assertEqual(one(COMMON, 55, 12.0), one(COMMON, 55, 9.0)); self.assertEqual(one(COMMON, 55, TABLE['levels'][-1]), one(COMMON, 55, 16.5))

    def test_charts_below_12_only_steady_the_lower_end(self):
        r = random.Random(5)
        lower = [(round(r.uniform(10, 11.9), 1), {t: math.exp(r.gauss(4 + 1.4 * (r.uniform(10, 12) - 13.5), 0.8)) for t in DIMENSIONS}) for _ in range(200)]
        both = fit(ROWS + lower, RELIABLE)
        self.assertEqual(both['levels'], TABLE['levels'])
        for t in DIMENSIONS: self.assertEqual(both['kinds'][t]['whole'], TABLE['kinds'][t]['whole'])
        self.assertEqual(one(COMMON, 300, 14.5, both), one(COMMON, 300, 14.5))


    def test_within_a_level_the_trend_is_taken_out(self):
        """Else charts of the same constant would look alike beside those a little lower and higher."""
        steep = [(c, {t: math.exp(9 + 4 * (c - 13.5) + 0.2 * random.Random(f'{c}{t}{i}').gauss(0, 1)) for t in DIMENSIONS}) for i, (c, _) in enumerate(ROWS)]
        table = fit(steep, RELIABLE)
        for c in table['levels'][1:-1]:
            marks = [one(COMMON, math.exp(9 + 4 * (c - 13.5) + 0.2 * z), c, table)['relative'] for z in (-1.28, 0, 1.28)]   # one in ten has less, one in ten more
            for got, want in zip(marks, (-40, 0, 40)): self.assertAlmostEqual(got, want, delta=9, msg=c)

    def test_far_beyond_the_others_it_goes_on_as_fast_as_they_got_fewer(self):
        r = random.Random(4)
        for power in (1.5, 4):   # the share above x falls as x ** -power
            rows = [(c, {t: 20 * (1 - r.random()) ** (-1 / power) for t in DIMENSIONS}) for c, _ in ROWS]
            table = fit(rows, RELIABLE)
            top = 20 * 0.01 ** (-1 / power)   # one chart in 100 has more
            for x, above in ((top, 1), (top * 10 ** (1 / power), 0.1)): self.assertAlmostEqual(math.log10((100 - one(COMMON, x, 13.5, table)['score']) / above), 0, delta=0.35, msg=(power, above))


class Both(unittest.TestCase):
    def test_grow_with_the_raw_value_inside_their_bounds(self):
        xs = [0] + [1.1 ** k for k in range(-20, 120)]
        for t in DIMENSIONS:
            for c in (12, 13.7, 15.4, 16):
                marks = [one(t, x, c) for x in xs]
                for m, least, most in (('score', 0, 100), ('relative', -50, 50)):
                    v = [q[m] for q in marks]
                    self.assertEqual(v, sorted(v), (t, c, m)); self.assertTrue(least <= v[0] and v[-1] <= most)
                self.assertGreater(marks[-1]['relative'], 49); self.assertGreater(marks[-1]['score'], 99)


class Table(unittest.TestCase):
    def test_goes_through_json(self):
        again = json.loads(json.dumps(TABLE))
        self.assertEqual(again, TABLE)
        for c, r in ROWS[:20]: self.assertEqual(score(r, c, again), score(r, c, TABLE))

    def test_does_not_hang_on_the_order_of_the_charts(self):
        other = ROWS[:]; random.Random(2).shuffle(other)
        self.assertEqual(fit(other, RELIABLE), TABLE)

    def test_holds_no_extreme_and_little_of_any_one_chart(self):
        for t in (COMMON, RARE):
            values = sorted(r[t] for _, r in ROWS)
            kept = TABLE['kinds'][t]['whole']
            self.assertLess(kept[-1], values[-4]); self.assertGreaterEqual(kept[0], SLIGHT)
            n = max(range(len(ROWS)), key=lambda i: ROWS[i][1][t])
            for rows in (ROWS[:n] + ROWS[n + 1:], ROWS[:n] + [(ROWS[n][0], {**ROWS[n][1], t: 1e6})] + ROWS[n + 1:]):   # taken out, or far larger still
                table = fit(rows, RELIABLE)['kinds'][t]
                pairs = list(zip(table['whole'], kept)) + [p for a, b in zip(table['levels'], TABLE['kinds'][t]['levels']) for p in zip(a[2:], b[2:])]
                self.assertLess(max(abs(a / b - 1) for a, b in pairs[:len(kept)]), 0.1)

    def test_every_quantile_is_the_mean_of_several_charts(self):
        xs = [(float(k), 1.0) for k in range(100)]
        self.assertEqual(len(scores.quantiles(xs, scores.GRID)), len(scores.GRID))
        low = scores.quantiles([(0.0, 1.0)] * (scores.MANY - 1) + [(80.0, 1.0)] * 100, (0.0,))[0]
        self.assertEqual(low, 80 / scores.MANY)

    def test_too_few_charts_make_no_table(self):
        rows = [(c, {**r, RARE: 0.0 if k >= 30 else 40.0}) for k, (c, r) in enumerate(ROWS)]
        with self.assertRaisesRegex(ValueError, RARE): fit(rows, RELIABLE)

    def test_no_level_for_a_few_very_hard_ones(self):
        high = [(16.0, r) for _, r in ROWS[:5]]
        self.assertEqual(fit(ROWS + high, RELIABLE)['levels'], TABLE['levels'])


class Display(unittest.TestCase):
    def test_groups_hold_every_dimension_once(self):
        self.assertEqual(sorted(t for g in GROUPS.values() for t in g), sorted(DIMENSIONS))

    def test_axes_say_the_same_as_marks(self):
        self.assertTrue(6 <= len(AXES) <= 8)
        members = [t for a in AXES.values() for t in a]
        self.assertEqual(len(members), len(set(members))); self.assertLessEqual(set(members), set(DIMENSIONS))
        marks = [axes(score(r, c, TABLE), TABLE) for c, r in ROWS]
        self.assertEqual(list(marks[0]), list(AXES))
        for a in AXES:
            self.assertAlmostEqual(average([m[a]['score'] >= 80 for m in marks]), 0.2, delta=0.03)
            self.assertAlmostEqual(average([m[a]['relative'] for m in marks]), 0, delta=1.5)
            self.assertAlmostEqual(average([m[a]['relative'] >= 30 for m in marks]), 0.2, delta=0.03)

    def test_an_axis_of_which_there_is_nothing_is_0(self):
        for a in axes(score({}, 14, TABLE), TABLE).values(): self.assertEqual(a['score'], 0); self.assertLess(a['relative'], 0)
        for a in axes(score({t: 1e5 for t in DIMENSIONS}, 14, TABLE), TABLE).values(): self.assertGreater(a['score'], 97); self.assertGreater(a['relative'], 47)

    def test_a_table_without_some_techniques_leaves_out_their_axes(self):
        few = fit([(c, {t: r[t] for t in (COMMON, 'Jacks', 'Tateren')}) for c, r in ROWS], {})
        self.assertEqual(list(few['axes']), ['纵连']); self.assertEqual(few['kinds'][COMMON]['reliable'], 0)
        self.assertLessEqual(set(tags({'Jacks': 1e5, 'Tateren': 0}, 13, few)), {'Jacks'})


class Player(unittest.TestCase):
    """What an analysis of a player's scores gets."""
    def test_every_technique_once_but_those_that_say_nothing_of_a_player(self):
        self.assertEqual(sorted(t for ts in ITEMS.values() for t in ts), sorted(set(DIMENSIONS) - set(UNRATED)))
        self.assertEqual(ITEMS['锁手·长条'], ('Anchor Hold', 'holds')); self.assertEqual(max(len(ts) for n, ts in ITEMS.items() if n != '锁手·长条'), 1)

    def test_his_radar(self):
        self.assertNotIn('抬手', PLAYER_AXES); self.assertEqual(len(PLAYER_AXES), len(AXES) - 1)
        self.assertFalse({t for ts in PLAYER_AXES.values() for t in ts} & {*UNRATED, 'AIR'})

    def test_equal_numbers_are_equally_unusual(self):
        for sets in (ITEMS, PLAYER_AXES):
            marks = [unusual(score(r, c, TABLE), TABLE, sets) for c, r in ROWS]
            self.assertEqual(set(marks[0]), set(sets))
            for name, ts in sets.items():
                xs = [m[name] for m in marks]
                self.assertAlmostEqual(average(xs), 0, delta=0.05)
                self.assertAlmostEqual(average([x * x for x in xs]) ** 0.5, len(ts) ** -0.5, delta=0.05)   # (made up, the members of one have nothing to do with each other)
        self.assertLess(TABLE['kinds'][RARE]['spread'], TABLE['kinds'][COMMON]['spread'] - 3)


class Words(unittest.TestCase):
    def test_no_decimals_where_there_is_nothing_to_compare_with(self):
        for x, text in ((12, '12.0'), (15.74, '15.7'), (15.76, '16'), (15.8, '16'), (16.54, '16'), (16.6, '16+'), (18.9, '16+')): self.assertEqual(shown(x), text, x)
        for x in (15.75, 15.76, 16.54, 16.56): self.assertEqual(shown(x), shown(round(x, 1)))   # rounded before or not


class Tags(unittest.TestCase):
    def test_only_the_sheets_names(self):
        self.assertLessEqual(set(TAGS), set(DIMENSIONS)); self.assertEqual(len(TAGS), 15)
        self.assertNotIn('Gimmick', TAGS); self.assertNotIn(COMMON, tags({COMMON: 1e5}, 13, TABLE))

    def test_what_a_chart_is_full_of_and_nothing_it_has_not(self):
        self.assertEqual(tags({}, 14, TABLE), [])
        for t in TAGS: self.assertEqual(tags({t: 1e5}, 14, TABLE), [t])

    def test_the_clearest_first(self):
        self.assertEqual(tags({'Trill': 3000, 'Jacks': 1e6}, 14, TABLE)[0], 'Jacks')

    def test_more_of_it_never_loses_a_tag(self):
        for t in TAGS:
            had = [t in tags({t: 1.3 ** k}, 13.6, TABLE) for k in range(50)]
            self.assertEqual(had, sorted(had)); self.assertTrue(had[-1])


if __name__ == '__main__':
    unittest.main()
