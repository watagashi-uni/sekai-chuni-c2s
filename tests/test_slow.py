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


def notes(start, step, n):   # the hands in turn, never where they were
    return [Note('TAP', start + k * step, (2, 10, 0, 12, 4, 8)[k % 6], 3) for k in range(n)]


def chart(*groups, sfl=(), slp=(), sla=()):
    """At 120: a measure is two seconds."""
    return Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)], sfl=list(sfl), slp=list(slp), sla=list(sla), notes=[n for g in groups for n in g]).sort()


def burden(c): return slow.burden(c, perform(c))
def places(c): return slow.places(c, perform(c))


class Burden(unittest.TestCase):
    RUN = notes(4 * RES, S16, 64)   # 4 measures, 8 seconds

    def test_nothing_without_a_slow_part_or_without_notes_in_it(self):
        for sfl in ((), [(4 * RES, 4 * RES, 1.5)], [(4 * RES, 4 * RES, 0.96)], [(12 * RES, 4 * RES, 0.5)]):
            c = chart(self.RUN, sfl=sfl)
            self.assertEqual((burden(c), places(c)), (0, []), sfl)

    def test_slower_longer_and_denser_is_harder(self):
        by_speed = [burden(chart(self.RUN, sfl=[(4 * RES, 4 * RES, v)])) for v in (0.9, 0.75, 0.5, 0.3)]
        self.assertEqual(by_speed, sorted(by_speed)); self.assertGreater(by_speed[0], 0)
        by_length = [burden(chart(self.RUN, sfl=[(4 * RES, n * RES, 0.5)])) for n in (1, 2, 4)]
        self.assertEqual(by_length, sorted(by_length)); self.assertGreater(by_length[2], 1.4 * by_length[1])
        self.assertGreater(by_length[2], 3 * burden(chart(notes(4 * RES, S8, 32), sfl=[(4 * RES, 4 * RES, 0.5)])))   # the same seconds, half the notes

    def test_a_few_notes_for_show_are_not_hard(self):
        whole = [(4 * RES, 4 * RES, 0.5)]
        self.assertEqual(burden(chart(notes(4 * RES, RES, 4), sfl=whole)), 0)
        self.assertLess(burden(chart(notes(4 * RES, RES // 2, 8), sfl=whole)), burden(chart(self.RUN, sfl=whole)) / 20)

    def test_now_and_then_a_note_over_a_long_one_is_for_show(self):
        def over(step, n): return chart([Note('HOLD', 4 * RES, 0, 16, 4 * RES)], notes(4 * RES + step, step, n), sfl=[(4 * RES, 4 * RES, 0.6)])
        thin, dense = burden(over(RES // 4, 15)), burden(over(S16, 63))   # 2 and 8 rows a second
        self.assertGreater(thin, 0); self.assertLess(thin, dense / 20)
        self.assertLess(thin, burden(chart(self.RUN, sfl=[(4 * RES, 4 * RES, 0.6)])) / 5)

    def test_what_goes_on_as_it_began_is_read_once(self):
        def hard(*groups): return burden(chart(*groups, sfl=[(4 * RES, 4 * RES, 0.5)]))
        def on(cells, n=64): return [Note('TAP', 4 * RES + k * S16, cells[k % len(cells)], 2) for k in range(n)]
        run = hard(on((9, 13, 11, 14, 10, 12)))
        for cells in ((11, 13), (11,)): self.assertLess(hard(on(cells)), run / 2, cells)   # one hand's trill, a jack
        self.assertGreater(hard(on((9, 13, 11, 14, 10, 12)), on((0, 4, 2, 5, 1, 3))), 1.3 * run)   # two places at once, both new

    def test_what_is_new_in_a_row(self):
        def row(tick, *cells, part=1, width=2): return tick, 0, 1, part, {(c, width) for c in cells}
        def new(*rows): return slow.unread(rows, len(rows) - 1)
        self.assertEqual([new(row(0, 4)), new(row(0, 1, 5, 9)), new(row(0, 1, 3, 5))], [1, 3, 2 / 3])   # one place, three, and one of six keys
        self.assertEqual([new(row(0, 4, width=w)) for w in (4, 8, 16)], [1, 0.5, 0.25])
        self.assertEqual([new(row(0, 4), row(24, 4)), new(row(0, 4), row(24, 8), row(48, 4))], [0, 0])
        self.assertEqual(new(row(0, 4), row(24, 8), row(48, 4, 12)), 1)   # one of the two is new
        self.assertEqual(new(row(0, 4), row(24, 8), row(48, 4), row(60, 8)), 1)   # sooner than the beat was
        self.assertEqual(new(row(0, 4, part=0), row(24, 4)), 1)   # that was before the slow part

    def test_wide_keys_far_apart_are_seen_easily(self):
        def hard(width, step, n): return burden(chart([Note('TAP', 4 * RES + k * step, (0, 6, 3, 8, 1, 7)[k % 6], width) for k in range(n)], sfl=[(4 * RES, 4 * RES, 0.5)]))
        self.assertLess(hard(8, S8, 32), hard(3, S8, 32) / 2); self.assertLess(hard(3, S8, 32), hard(3, S16, 64) / 2)

    def test_close_on_the_screen(self):
        def there(n, places=1): return [(k / n, places) for k in range(10 * n)]
        self.assertEqual([slow.crowded(there(6), 5, q) for q in (1, 2)], [1, 1])   # 6 a second, at half the speed and at a quarter
        at = [slow.crowded(there(n), 5, 0.5) for n in (1, 2, 4)]
        self.assertEqual(at, sorted(at)); self.assertLess(at[0], 0.1); self.assertGreater(at[2], 0.2)
        self.assertAlmostEqual(slow.crowded(there(2, 2), 5, 0.5), at[2], delta=0.1)   # two at once are as many as one twice as often
        self.assertEqual(slow.crowded(there(8, 0), 5, 2), 0)

    def test_what_was_hard_before_does_not_count(self):
        after, sfl = notes(4 * RES, RES // 2, 8), [(4 * RES, 4 * RES, 0.5)]
        self.assertAlmostEqual(burden(chart(notes(2 * RES, S16, 32), after, sfl=sfl)), burden(chart(notes(2 * RES, RES // 2, 4), after, sfl=sfl)), delta=0.05)

    def test_the_note_after_a_run_is_not_the_hardest(self):
        c = chart(self.RUN, [Note('TAP', 8 * RES + S8, 6, 3)], sfl=[(4 * RES, 6 * RES, 0.5)])
        by_row = [x for _, x, _ in slow.rows(c, perform(c))]
        self.assertEqual(len(by_row), 64); self.assertLess(by_row[-1], max(by_row) / 2)

    def test_stops_and_jerks_are_not_slow_parts(self):
        for sfl in ([(4 * RES, 4 * RES, 0.0)], [(4 * RES, 4 * RES, 0.05)], [(4 * RES + RES * k, RES // 8, 0.5) for k in range(4)], [(5 * RES, RES // 3, 0.5)]):
            self.assertEqual(slow.parts(chart(self.RUN, sfl=sfl)), {}, sfl)
        [part] = slow.parts(chart(self.RUN, sfl=[(4 * RES + k * RES // 2, RES // 4, 0.5) for k in range(8)]))[0]   # half a second each, near each other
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
    def test_from_nothing_to_all(self):
        self.assertEqual([slow.score(13.0, x) for x in (0, 0.001, slow.HALF, 1000)], [0, 1, 50, 99])
        marks = [slow.score(13.0, x / 20) for x in range(1, 101)]; self.assertEqual(marks, sorted(marks))

    def test_for_its_constant(self): self.assertLess(slow.score(15.0, 0.5), slow.score(13.0, 0.5))


if __name__ == '__main__': unittest.main()
