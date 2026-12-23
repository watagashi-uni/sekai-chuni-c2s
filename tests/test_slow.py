"""tools/slow.py on charts made up here."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools')]
import slow   # noqa: E402
from c2s import RES, Chart, Note, load_c2s, save_c2s   # noqa: E402
from fingers import perform   # noqa: E402

S16, S8 = RES // 16, RES // 8


def notes(start, step, n): return [Note('TAP', start + k * step, (2, 10)[k % 2], 3) for k in range(n)]


def chart(*groups, sfl=(), slp=(), sla=()):
    """At 120: a measure is two seconds."""
    return Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)], sfl=list(sfl), slp=list(slp), sla=list(sla), notes=[n for g in groups for n in g]).sort()


def burden(c): return slow.burden(c, perform(c))
def places(c): return slow.places(c, perform(c))


class Burden(unittest.TestCase):
    TRILL = notes(4 * RES, S16, 64)   # 4 measures, 8 seconds

    def test_nothing_without_a_slow_part_or_without_notes_in_it(self):
        for sfl in ((), [(4 * RES, 4 * RES, 1.5)], [(4 * RES, 4 * RES, 0.96)], [(12 * RES, 4 * RES, 0.5)]):
            c = chart(self.TRILL, sfl=sfl)
            self.assertEqual((burden(c), places(c)), (0, []), sfl)

    def test_slower_longer_and_denser_is_harder(self):
        by_speed = [burden(chart(self.TRILL, sfl=[(4 * RES, 4 * RES, v)])) for v in (0.9, 0.75, 0.5, 0.3)]
        self.assertEqual(by_speed, sorted(by_speed)); self.assertGreater(by_speed[0], 0)
        by_length = [burden(chart(self.TRILL, sfl=[(4 * RES, n * RES, 0.5)])) for n in (1, 2, 4)]
        self.assertEqual(by_length, sorted(by_length)); self.assertGreater(by_length[2], 1.4 * by_length[1])
        self.assertGreater(by_length[2], 3 * burden(chart(notes(4 * RES, S8, 32), sfl=[(4 * RES, 4 * RES, 0.5)])))   # the same seconds, half the notes

    def test_a_few_notes_for_show_are_not_hard(self):
        whole = [(4 * RES, 4 * RES, 0.5)]
        self.assertEqual(burden(chart(notes(4 * RES, RES, 4), sfl=whole)), 0)
        self.assertLess(burden(chart(notes(4 * RES, RES // 2, 8), sfl=whole)), burden(chart(self.TRILL, sfl=whole)) / 20)

    def test_now_and_then_a_note_over_a_long_one_is_for_show(self):
        def over(step, n): return chart([Note('HOLD', 4 * RES, 0, 16, 4 * RES)], notes(4 * RES + step, step, n), sfl=[(4 * RES, 4 * RES, 0.6)])
        thin, dense = burden(over(RES // 4, 15)), burden(over(S16, 63))   # 2 and 8 rows a second
        self.assertGreater(thin, 0); self.assertLess(thin, dense / 20)
        self.assertLess(thin, burden(chart(self.TRILL, sfl=[(4 * RES, 4 * RES, 0.6)])) / 5)

    def test_close_on_the_screen(self):
        self.assertEqual([slow.crowded([k / 4 for k in range(40)], 5, q) for q in (1, 2)], [1, 1])   # 4 a second, at half the speed and at a quarter
        at = [slow.crowded([k / n for k in range(10 * n)], 5, 0.5) for n in (1, 2, 4)]
        self.assertEqual(at, sorted(at)); self.assertLess(at[0], 0.1); self.assertGreater(at[2], 0.6)

    def test_what_was_hard_before_does_not_count(self):
        after, sfl = notes(4 * RES, RES // 2, 8), [(4 * RES, 4 * RES, 0.5)]
        self.assertAlmostEqual(burden(chart(notes(2 * RES, S16, 32), after, sfl=sfl)), burden(chart(notes(2 * RES, RES // 2, 4), after, sfl=sfl)), delta=0.05)

    def test_the_note_after_a_run_is_not_the_hardest(self):
        c = chart(self.TRILL, [Note('TAP', 8 * RES + S8, 6, 3)], sfl=[(4 * RES, 6 * RES, 0.5)])
        by_row = [x for _, x, _ in slow.rows(c, perform(c))]
        self.assertEqual(len(by_row), 64); self.assertLess(by_row[-1], max(by_row) / 2)

    def test_stops_and_jerks_are_not_slow_parts(self):
        for sfl in ([(4 * RES, 4 * RES, 0.0)], [(4 * RES, 4 * RES, 0.05)], [(4 * RES + RES * k, RES // 8, 0.5) for k in range(4)], [(5 * RES, RES // 3, 0.5)]):
            self.assertEqual(slow.parts(chart(self.TRILL, sfl=sfl)), {}, sfl)
        [part] = slow.parts(chart(self.TRILL, sfl=[(4 * RES + k * RES // 2, RES // 4, 0.5) for k in range(8)]))[0]   # half a second each, near each other
        self.assertEqual(len(part), 8)


class Timelines(unittest.TestCase):
    def test_a_key_follows_the_timeline_of_its_area(self):
        both, slp = notes(4 * RES, S16, 64), [(4 * RES, 4 * RES, 0.5, 7)]
        self.assertEqual(burden(chart(both, slp=slp)), 0)   # nothing is on that line
        all_, left = (burden(chart(both, slp=slp, sla=[(4 * RES, 0, w, 4 * RES, 7)])) for w in (16, 6))
        self.assertGreater(all_, left); self.assertGreater(left, 0)
        self.assertAlmostEqual(all_, burden(chart(both, sfl=[(4 * RES, 4 * RES, 0.5)])))
        self.assertAlmostEqual(all_, burden(chart(both, slp=[(4 * RES, 4 * RES, 0.5, 0)])))
        [p] = places(chart(both, slp=[*slp, (4 * RES, 4 * RES, 0.75, 0)], sla=[(4 * RES, 0, 6, 4 * RES, 7)]))   # two lines at once: one place
        self.assertEqual((p['slowest'], p['fastest'], p['keys'], slow.times(p)), (0.5, 0.75, 63, '0.5～0.75 倍'))
        self.assertAlmostEqual(p['share'], 1)

    def test_a_file_keeps_them(self):
        c = chart(notes(4 * RES, S16, 8), sfl=[(0, RES, 0.5)], slp=[(RES, RES, 0.25, 3)], sla=[(RES, 4, 8, RES, 3)])
        with tempfile.TemporaryDirectory() as folder:
            save_c2s(c, Path(folder, 'x.c2s')); d = load_c2s(Path(folder, 'x.c2s'))
        self.assertEqual((d.sfl, d.slp, d.sla), (c.sfl, c.slp, c.sla))


class Places(unittest.TestCase):
    def test_where_and_how_much(self):
        c = chart(notes(4 * RES, S16, 64), notes(12 * RES, S8, 16), sfl=[(4 * RES, 4 * RES, 0.5), (12 * RES, 2 * RES, 0.8)])
        a, b = places(c)
        self.assertEqual((a['from'], a['to'], a['keys'], slow.times(a)), (4 * RES + S16, 8 * RES - S16, 63, '0.5 倍'))   # at the first note nothing slow was seen yet
        self.assertEqual((a['seconds'], b['seconds'], slow.times(b)), (8, 4, '0.8 倍'))
        self.assertGreater(a['share'], 0.9); self.assertAlmostEqual(a['share'] + b['share'], 1)


class Mark(unittest.TestCase):
    TABLE = slow.fit([(13.0, x) for x in range(101)] + [(13.0, 0)] * 500)

    def test_among_those_that_have_any(self):
        self.assertEqual(self.TABLE['marks'][0], 1); self.assertEqual(self.TABLE['marks'][-1], 100); self.assertEqual(len(self.TABLE['marks']), 21)
        self.assertEqual([slow.score(13.0, x, self.TABLE) for x in (0, 0.1, 1000)], [0, 1, 99])
        self.assertAlmostEqual(slow.score(13.0, 50.5, self.TABLE), 50, delta=0.2)
        marks = [slow.score(13.0, x, self.TABLE) for x in range(1, 101)]; self.assertEqual(marks, sorted(marks))

    def test_for_its_constant(self):
        self.assertLess(slow.score(15.0, 50, self.TABLE), slow.score(13.0, 50, self.TABLE))
        self.assertEqual(len(slow.fit([(13.0, 0.0)])['marks']), 21)


if __name__ == '__main__': unittest.main()
