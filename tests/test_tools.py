"""python3 -m unittest discover -s tests     (no game data: charts made up here)"""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'examples')]
import build, constants, marks, preview, publish, settings   # noqa: E401,E402
from c2s import RES, Chart, Crush, Line, Long, Note, load_c2s, load_pjsk, save_c2s   # noqa: E402
from check import air_obstructions, check, overlapping_tips, slide_links   # noqa: E402
from compare import (covered_pickups, flick_taps, forgiven, guide_entries, guide_jumps, guide_steps, guided_ups, long_trace_rubs, lost_attacks,
                     made_up, merged_chords, missing, missing_lifts, narrow_swipes, opposed_swipes,
                     relay_taps, repeated_sweeps, scrub_slides, sweep_landings, sweep_restarts, swipe_pauses, swipe_turns,
                     trace_restarts, unlifted_lines, up_rubs)   # noqa: E402
from demo import Score, demo   # noqa: E402
from draft import (approach, draft, finish, guard, guided_swipes, hold_restrikes, late_branches, shared_heads, slide_pickups,
                   sweep_paths, sweep_relays, tail_traces, trace_pickups)   # noqa: E402
from edit import Edit   # noqa: E402
from hands import play   # noqa: E402


class Charts(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)

    def pjsk(self, score):
        path = self.dir / 'score.json'
        path.write_text(json.dumps(score if isinstance(score, dict) else score.json()))
        return load_pjsk(path)

    def again(self, chart):
        """The chart as it is after a file."""
        save_c2s(chart, self.dir / 'chart.c2s')
        return load_c2s(self.dir / 'chart.c2s')


class AirVisibility(Charts):
    def test_two_straight_lifts_over_a_narrower_chord(self):
        # 0709 APPEND m73: the offending bars are implicit in AHD.
        s = Score(bpm=200)
        for x in (2, 6): s.flick(1.125, x, 4)
        for x in (3, 6): s.tap(1.375, x, 3)
        for x in (0, 4, 8): s.flick(1.5, x, 4)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        for x in (4, 8): e.line(1.125, x, 1.375, x)
        c = self.again(e.c)
        self.assertFalse(c.crushes)
        self.assertEqual([t for t, msg in check(c) if 'AIR ACTION' in msg], [528, 528])
        before = c.heads()
        c = self.again(finish(p, c))
        self.assertEqual(c.heads(), before)
        self.assertEqual([l.points[-1] for l in c.lines],
                         [(528, 3, 5, 1, False), (528, 8, 5, 1, False)])
        self.assertTrue(all(n.air for n in c.notes if n.tick == 576))
        self.assertFalse(check(c) or missing(p, c))
        self.assertEqual(self.again(finish(p, c)), c)

    def test_slide_descent_preserves_a_bend_and_a_clear_action(self):
        s = Score(bpm=120)
        s.chain((1, 0, 3), (1.25, 0, 3), flick=True)
        s.chain((2, 9, 3), (2.5, 6, 3))
        s.tap(1.5, 6, 3)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.line(1.25, 0, 2, 12, via=[(1.5, 4, 4, 5, True), (1.875, 10, 4, 5)])
        # The first ACTION touches only the edge of the other tap.
        self.assertEqual([t for t, msg in check(e.c) if 'AIR ACTION' in msg], [768])
        c = self.again(finish(p, e.c))
        line, = c.lines
        self.assertEqual(line.target, 'HLD')
        self.assertEqual(line.points, [(480, 0, 4, 5, False), (576, 4, 4, 5, True),
                                       (672, 8, 4, 5, False), (720, 10, 4, 3, False),
                                       (768, 12, 4, 1, False)])
        self.assertEqual(c.heads(), e.c.heads())
        self.assertFalse(list(air_obstructions(c)))

    def test_hidden_bend_and_an_action_above_a_held_slide(self):
        s = Score()
        s.flick(1, 0, 3)
        s.chain((1, 9, 3), (2, 3, 3))
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.line(1, 0, 2.25, via=[(1.25, 10, 4, 5), (1.5, 6, 3, 5, True)])
        e.plates((2, 7, 2, 5))
        self.assertEqual([(t, msg.split()[2]) for t, msg in check(e.c) if ' hides ' in msg],
                         [(576, 'ACTION'), (768, 'CRUSH')])
        c = self.again(finish(p, e.c))
        self.assertEqual([q[4] for q in c.lines[0].points], [False, False, False, True])
        self.assertEqual(c.longs, e.c.longs)
        self.assertFalse(c.crushes or list(air_obstructions(c)))

    def test_moving_crush_checks_each_cut_including_the_end(self):
        s = Score(bpm=120)
        s.tap(1.25, 5, 2)
        s.trace(1.5, 10, 2)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.crush(1, 1.5, 0, 4, cell2=12, w2=4, height2=7, every=1/8, color='BLK')
        e.draw((1, 8), (1.5, 8))
        c = self.again(e.c)
        self.assertEqual([(t, k) for _, _, (t, _, _), (_, _, _, k) in air_obstructions(c)],
                         [(480, 'TAP'), (576, 'FLK')])
        # 1.125 and 1.375 are exactly 250 ms ahead of the strikes.
        c = self.again(finish(p, c))
        self.assertEqual([pt for z in c.crushes for pt in z.plates()],
                         [(384, 0, 4, 5), (432, 3, 4, 5.5), (528, 9, 4, 6.5)])
        self.assertEqual(sorted(z.color for z in c.crushes if not z.interval), ['BLK', 'GRY'])
        self.assertFalse(list(air_obstructions(c)))

    def test_only_strikes_on_the_bars_keys_count(self):
        s = Score(bpm=120)
        s.tap(1, 3, 3)
        s.tap(1.125, 0, 3)
        s.chain((2, 0, 3), (2.5, 0, 3))
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.plates((1, 0, 4, 5), (1+1/RES, 0, 4, 5), (2.25, 3, 3, 5))
        e.crush(1.5, 2, 8, 8, cell2=0, w2=4, every=None)
        e.draw((1, 1), (2.5, 1), height=5)
        self.assertEqual([t for t, msg in check(e.c) if 'AIR CRUSH' in msg], [385, 864])
        c = self.again(finish(p, e.c))
        self.assertEqual([z.tick for z in c.crushes if z.interval], [384, 576])
        self.assertEqual(len(c.longs), 1)
        self.assertFalse(list(air_obstructions(c)))

    def test_a_real_last_up_can_fit_beside_the_next_key(self):
        s = Score(bpm=180)
        s.flick(1, 0, 6)
        s.tap(1.375, 3, 3)
        e = Edit(draft(self.pjsk(s))[0], offset=2)
        e.line(3, 0, 3.25)
        self.assertTrue(list(air_obstructions(e.c)))
        with self.assertRaises(ValueError): e.action_span(3.25, 7, 4)
        with self.assertRaises(ValueError): e.action_span(3, 0, 4)
        e.action_span(3.25, 0, 4)
        c = self.again(finish(None, e.c))
        self.assertEqual(c.lines[0].points[-1], (480, 0, 4, 5, True))
        self.assertFalse(check(c))

    def test_straight_continuation_does_not_land_in_the_middle(self):
        s = Score()
        s.flick(1, 0, 3)
        s.tap(1.25, 0, 3)
        e = Edit(draft(self.pjsk(s))[0])
        e.line(1, 0, 1.75, via=[(1.25, 0, 4, 5, True), (1.5, 0, 4, 5, True)])
        c = self.again(e.c)
        line, = c.lines
        self.assertEqual(len(line.points), 4)
        self.assertIn('    1.250 AIR ACTION 0+4 height 5', marks.near(c, 480, 481))
        c = self.again(finish(None, c))
        line, = c.lines
        self.assertEqual(line.points[1:], [(480, 0, 4, 5, False), (576, 0, 4, 5, True),
                                           (672, 0, 4, 5, True)])
        self.assertFalse(any('ACTION' in s for s in marks.near(c, 480, 481)))

    def test_one_burst_cannot_be_left_floating_a_tick_after_its_pickup(self):
        s = Score()
        s.flick(1, 0, 6, direction=1)
        s.flick(1, 6, 6, direction=2)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.burst(1)
        self.assertEqual(len(list(air_obstructions(e.c))), 2)
        c = self.again(finish(p, e.c))
        self.assertFalse(c.crushes)
        self.assertEqual([n.air for n in c.notes], ['AUL', 'AUR'])

    def test_mark_and_source_compare_use_the_moving_plates_own_time(self):
        s = Score(bpm=120)
        s.flick(1, 0, 3)
        s.flick(1.125, 9, 3)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.crush(1, 1.125, 0, 4, height=3, cell2=12, height2=7, every=1/16)
        self.assertEqual(marks.near(e.c, 407, 409), ['    1.062 AIR CRUSH 6+4 height 5'])
        self.assertEqual(made_up(p, e.c), [408])


class Lifts(Charts):
    def test_a_guide_to_an_up_keeps_both_sides_of_a_jump_and_an_independent_tap(self):
        s = Score()
        s.tap(1, 0, 3, crit=True)
        s.chain((1, 0, 3), (1.125, 0, 3), (1.125, 6, 3), (1.5, 6, 3), guide=True)
        s.trace(1.25, 6, 3)
        s.add(1.5, 6, 3, base=11, category=8)
        s.tap(1.25, 0, 3)
        s.chain((2, 6, 3), (2.125, 6, 3))
        s.chain((2.125, 6, 3), (2.5, 6, 3), guide=True)
        s.add(2.5, 6, 3, base=11, category=8)
        p = self.pjsk(s)
        e = Edit(draft(p)[0], offset=2, source=p)
        self.assertEqual([f.tick for _, f in guided_ups(p, e.c)], [576, 960])
        e.guide_up(3, 1, 3.5, via=(3.25,))
        e.guide_up(4.125, 9, 4.5)
        c = self.again(finish(p, e.c))
        a, b = c.longs
        self.assertEqual(a.points[1:4], [(432, 0, 4, False), (434, 8, 4, False), (480, 8, 4, True)])
        self.assertTrue(a.ex and a.air and b.air)
        self.assertEqual([q[0] for q in b.points], [768, 816, 960])
        self.assertEqual([(n.tick, n.cell) for n in c.notes], [(480, 0)])
        self.assertFalse(list(guided_ups(p, c)) or list(guide_jumps(p, c)) or missing(p, c))
        del a.points[1:3]
        self.assertEqual(list(guide_jumps(p, c)), [(432, 384, 576)])

    def test_only_a_grounded_start_and_an_up_trace_can_make_a_lifting_guide(self):
        s = Score()
        s.tap(1, 0, 3)
        s.chain((1, 0, 3), (1.25, 0, 3), guide=True)
        s.add(1.25, 0, 3, base=11, category=8)
        p = self.pjsk(s)
        e = Edit(draft(p)[0], source=p)
        p.notes[-1].flick = 'R'
        with self.assertRaises(ValueError): e.guide_up(1, 0, 1.25)
        self.assertFalse(list(guided_ups(p, e.c)))
        p.notes[-1].flick = 'U'
        e.air(1, 0)
        with self.assertRaises(ValueError): e.guide_up(1, 0, 1.25)
        e.air(1, 0, '')
        with self.assertRaises(ValueError): e.guide_up(1, 0, 1.25, via=(1.125,))
        self.assertEqual(e.guide_up(1, 0, 1.25).kind, 'HLD')
        self.assertFalse(e.c.notes)

    def test_an_up_on_a_joined_step_can_pass_the_strip_to_the_other_hand(self):
        s = Score()
        s.chain((1, 0, 3, 2), (1.5, 3, 6))
        s.notes[-1]['noteBaseType'] = 12
        s.add(1.5, 3, 6, base=11, category=8)
        s.chain((1.5, 3, 6, 1), (2, 9, 3), flick=True)
        s.notes[-2]['noteBaseType'] = 9
        s.tap(1.75, 0, 3)
        p = self.pjsk(s)
        for up, end, head in ((4, 4, 8), (10, 8, 4)):
            e = Edit(draft(p)[0], source=p)
            self.assertEqual(list(missing_lifts(p, e.c)), [(576, 4, 8, 'U')])
            with self.assertRaises(ValueError): e.lift_step(1.5, up, 5)
            e.lift_step(1.5, up, 8)
            self.assertEqual([l.air for l in e.c.longs], ['AIR', 'AIR'])
            if up == 4: e.line(1.5, up, 1.75, 0)
            c = self.again(finish(p, e.c))
            a, b = c.longs
            self.assertEqual(a.points[-1], (576, end, 4, True))
            self.assertEqual(b.points[0], (576, head, 4, True))
            self.assertEqual((a.points[-2][0], b.points[1][0]), (574, 578))
            self.assertTrue(b.ex and b.air)
            self.assertEqual([n.tick for n in c.notes], [672])
            self.assertFalse(list(missing_lifts(p, c)) or missing(p, c) or check(c))
        p.notes[0].flick = 'L'
        e = Edit(draft(p)[0], source=p)
        self.assertEqual(list(missing_lifts(p, e.c)), [])
        with self.assertRaises(ValueError): e.lift_step(1.5, 4, 8)

    def test_rising_traces_keep_the_taper_and_the_other_hands_hits(self):
        s = Score(bpm=180)
        for i in range(9): s.add(1 + i/16, i, 12-i, base=11, category=8, crit=True)
        s.tap(1.5, 0, 3)
        p = self.pjsk(s)
        e = Edit(draft(p)[0], offset=2, source=p)
        self.assertEqual(list(up_rubs(p, e.c)), [(384, 576, 9)])
        e.up_run(3, 3.5, 9, actions=(3.25,))
        c = self.again(e.c)
        self.assertEqual([(n.tick, n.kind) for n in c.notes], [(384, 'CHR'), (576, 'TAP')])
        l, = c.lines
        self.assertEqual(l.target, 'CHR')
        self.assertEqual([q[1] for q in l.points], [0, 1, 3, 4, 5, 7, 8, 9, 11])
        self.assertEqual([q[0] for q in l.points if q[4]], [480, 576])
        self.assertFalse(c.crushes or check(c) or list(up_rubs(p, c)) or list(unlifted_lines(p, c)))

    def test_two_separate_up_runs_stay_vertical(self):
        s = Score()
        for i in range(8):
            s.add(1 + i/16, (6 if i < 4 else 0) + i%2, 5, base=11, category=8)
        p = self.pjsk(s)
        e = Edit(draft(p)[0], source=p)
        self.assertEqual(list(up_rubs(p, e.c)), [(384, 456, 4), (480, 552, 4)])
        with self.assertRaises(ValueError): e.up_run(1, 1+7/16, 8)
        with self.assertRaises(ValueError): e.up_run(1, 1+3/16, 4, actions=(1.01,))
        e.up_run(1, 1+3/16, 4)
        e.up_run(1.25, 1+7/16, 4)
        c = self.again(e.c)
        self.assertEqual([[q[1] for q in l.points] for l in c.lines], [[8, 8], [0, 0]])
        self.assertFalse(c.crushes or check(c))

    def test_no_up_run_when_the_flick_turns_or_splits(self):
        s = Score()
        for m in (1, 2):
            for i in range(4):
                s.add(m + i/16, 0, 3, base=11, category=8, direction=int(m == 1 and i == 1))
        s.add(2.125, 9, 3, base=11, category=8)
        p = self.pjsk(s)
        e = Edit(draft(p)[0], source=p)
        self.assertFalse(list(up_rubs(p, e.c)))
        for m in (1, 2):
            with self.assertRaises(ValueError): e.up_run(m, m+3/16, 4)
        self.assertFalse(e.c.lines)
        self.assertEqual(len(e.c.notes), 9)

    def test_line_origins_include_releases_and_ignore_continuations(self):
        s = Score()
        s.tap(1, 0, 3)
        s.flick(1, 9, 3)
        s.chain((2, 3, 3), (2.25, 6, 3), flick=True)
        s.add(3 + 4/RES, 0, 3, base=11, category=8)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.line(1, 0, 1.5, via=[(1.25, 0, 4, 5, True)])
        e.line(1, 12, 1.5)
        e.line(2.25, 8, 2.5)
        e.add('CHR', 3, 0, 4)
        e.line(3, 0, 3.25)
        self.assertEqual(list(unlifted_lines(p, self.again(e.c))), [(384, 0, 4)])

    def test_swipe_uses_the_incoming_guide_and_skips_a_crossing(self):
        s = Score()
        s.chain((1, 0, 3), (1.25, 6, 3), (1.5, 0, 3), guide=True)
        s.chain((1, 6, 3), (1.25, 0, 3), guide=True)
        for m, x in ((1.125, 3), (1.25, 6), (1.375, 3)): s.trace(m, x, 3)
        s.add(1.5, 0, 3, base=11, category=8, direction=2)
        e = Edit(Chart())
        for m, x, way in ((1.125, 4, 'L'), (1.25, 8, 'L'), (1.375, 4, 'R'), (1.5, 0, 'R')):
            e.add('FLK', m, x, 4, flick=way)
        self.assertEqual([(n.tick, way) for n, way in opposed_swipes(self.pjsk(s), self.again(e.c))],
                         [(480, 'R'), (528, 'L')])

    def test_up_traces_can_move_sideways_under_a_wide_guide(self):
        s = Score()
        s.chain((1, 0, 12), (1.5, 0, 12), guide=True)
        e = Edit(Chart())
        for i, (lane, x) in enumerate(((8, 11), (5, 7), (2, 3))):
            s.add(1+i/24, lane, 2, base=11, category=8)
            e.add('FLK', 1+i/24, x, 2, flick='R')
        p = self.pjsk(s)
        self.assertFalse(list(opposed_swipes(p, e.c)))
        self.assertEqual([(f.tick, way) for f, way in swipe_turns(p, e.c)],
                         [(384, 'L'), (400, 'L'), (416, 'L')])
        e.flicks(1, 1/24, 'LLL')
        self.assertFalse(list(swipe_turns(p, self.again(e.c))))

    def test_a_sweep_can_finish_on_a_trace_hold(self):
        s = Score()
        for i, x in enumerate((5, 3, 1)): s.trace(1+i/96, x, 2)
        e = Edit(Chart())
        e.add('FLK', 1, 7, 2, flick='R')
        e.add('FLK', 1+1/96, 4, 3, flick='L')
        e.hold(1+2/96, 1.5, 1, 3)
        p = self.pjsk(s)
        self.assertFalse(list(swipe_turns(p, e.c)))
        e.c.longs[0].ex = True
        self.assertEqual([(f.tick, way) for f, way in swipe_turns(p, e.c)], [(384, 'L')])

    def test_returning_brush_separated_by_a_stationary_guide(self):
        s = Score()
        e = Edit(Chart(bpms=[(0, 180)]))
        row = [(1, 8, 2), (1+1/96, 10, 2), (1.25, 10, 2), (1.25+1/96, 8, 2)]
        s.chain(*row, guide=True)
        for i, (m, x, w) in enumerate(row):
            s.trace(m, x, w)
            e.add('FLK', m, 11 if x == 8 else 13, 2 if x == 8 else 3, flick='L' if i > 1 else 'R')
        p = self.pjsk(s)
        self.assertEqual(list(swipe_pauses(p, e.c)), [(388, 480, 13, 3)])
        e.cut(1+1/96, 13)
        e.cut(1.25, 13)
        e.hold(1+1/96, 1.25, 13, 3, ex=True)
        c = self.again(e.c)
        self.assertFalse(list(swipe_pauses(p, c)) or missing(p, c) or check(c))

    def test_run_keeps_the_incoming_arrow_at_a_turn(self):
        s = Score()
        for i, lane in enumerate((0, 3, 6, 3, 0)): s.trace(1+i/16, lane, 3)
        s.tap(1.125, 9, 3)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        self.assertEqual([(n.tick, way) for n, way in swipe_turns(p, self.again(e.c))],
                         [(384, 'R'), (408, 'R')])
        e.flicks(1, 1/16, 'RRRLL')
        c = self.again(e.c)
        self.assertFalse(list(swipe_turns(p, c)))
        self.assertEqual([(n.tick, n.cell) for n in c.notes if n.kind == 'TAP'], [(432, 12)])
        self.assertEqual(''.join(n.flick for n in c.notes), 'RRRLL')

    def test_run_ignores_ambiguous_rows_and_explicit_directions(self):
        s = Score()
        for m in (1, 2, 3):
            s.trace(m, 0, 3)
            s.trace(m+.125, 6, 3)
        s.add(1.0625, 3, 3, base=11, category=8, direction=1)
        s.trace(2.0625, 3, 3)
        s.trace(2.0625, 9, 3)
        s.trace(3.0625, 6, 3)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        self.assertFalse(list(swipe_turns(p, e.c)))
        before = [n.flick for n in e.c.notes]
        for m, step, ways in ((2, 1/16, 'RRR'), (3, 1/16, 'LLLL'), (1, 1/16, 'R?L')):
            with self.assertRaises(ValueError): e.flicks(m, step, ways)
        self.assertEqual([n.flick for n in e.c.notes], before)

    def test_trace_run_respects_a_guide_start_under_a_wide_trace(self):
        s = Score()
        for i, lane in enumerate((0, 3, 6)): s.trace(1+i/16, lane, 6)
        s.chain((1.0625, 3, 3), (1.5, 0, 3), guide=True)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms))
        for i in range(3): e.add('FLK', 1+i/16, i*4, 8, flick='L')
        self.assertEqual([f.tick for f, _ in swipe_turns(p, e.c)], [384, 432])

    def test_narrow_trace_inside_a_swipe_and_independent_hits(self):
        s = Score(bpm=200)
        e = Edit(Chart(bpms=[(0, 200)]))
        for m in (1, 2, 3, 4, 5):
            s.trace(m, 5, 2, crit=True)
            e.add('TAP', m, 7, 2)
            e.add('FLK', m+(.125 if m == 3 else 1/32), 0 if m == 4 else 9, 3, flick='R')
        s.tap(2, 5, 2)
        e.add('CHR', 4.75, 7, 2)
        e.line(4.75, 7, 5, 7)
        p = self.pjsk(s)
        self.assertEqual([n.tick for n in narrow_swipes(p, self.again(e.c))], [384])
        e.flick(1, 7, 'R')
        c = self.again(e.c)
        self.assertEqual((c.notes[0].cell, c.notes[0].width, c.notes[0].flick), (7, 2, 'R'))
        self.assertFalse(list(narrow_swipes(p, c)))
        with self.assertRaises(ValueError): e.flick(1, 7, 'U')

    def test_opposite_hand_and_line_start(self):
        s = Score()
        s.flick(1, 0, 3)
        s.flick(1, 9, 3)
        p = self.pjsk(s)
        e = Edit(Chart())
        e.add('CHR', 1, 0, 4, air='AIR')
        e.add('CHR', 1, 12, 4)
        e.line(1, 0, 1.25)
        self.assertEqual(list(missing_lifts(p, self.again(e.c))), [(RES, 12, 4, 'U')])

    def test_release_and_trace_on_tail(self):
        s = Score()
        s.chain((1, 0, 3), (2, 0, 3), flick=True)
        for x in (0, 9): s.add(3, x, 3, base=11, category=8)
        p = self.pjsk(s)
        e = Edit(Chart())
        e.hold(1, 2 - 3/RES, 0, 4)
        e.hold(2.5, 3, 12, 4)
        self.assertEqual(list(missing_lifts(p, e.c)), [(2*RES, 0, 4, 'U'), (3*RES, 12, 4, 'U')])
        for l in e.c.longs: l.air = 'AIR'
        self.assertFalse(list(missing_lifts(p, self.again(e.c))))


class Draft(Charts):
    def test_a_held_strip_receives_an_exact_trace_head_but_not_a_new_strike(self):
        s = Score()
        for m, width in ((1, 3), (2, 3), (3, 6), (4, 3)):
            s.chain((m, 3, width), (m+.25, 3, width), crit=True)
            if m != 2: s.notes[-2].update(noteBaseType=4, category=4)
        e = Edit(Chart())
        e.hold(.75, 3.5, 4, 4)
        self.assertEqual([(t, what) for t, _, _, what in missing(self.pjsk(s), self.again(e.c))],
                         [(2*RES, 'head of a long note'), (3*RES, 'head of a long note'),
                          (4*RES, 'head of a long note')])

    def test_check_for_a_trace_counted_as_a_swipe_on_its_guide(self):
        s, e = Score(), Edit(Chart())
        for m in (1, 2, 3, 4, 5):
            tip = m+.25 + (36 if m == 3 else 4)/RES
            if m != 5: s.chain((m, 4, 3), (m+.25, 3, 6), (tip, 9, 3), guide=True)
            if m == 4: s.add(m+.25, 3, 6, base=11, category=8)
            else: s.trace(m+.25, 3, 6)
            e.slide((m, 5, 4), (m+.25, 4, 8, False), (tip, 12, 4))
            e.add('FLK', m+.25, 4, 8, flick='R', air='AUR' if m == 2 else '')
        p, c = self.pjsk(s), self.again(e.c)
        self.assertEqual([(n.tick, l.last) for n, l in guide_steps(p, c)], [(480, 484)])
        c.notes[0].cell = 0
        self.assertFalse(list(guide_steps(p, c)))

    def test_a_strike_starts_the_unjudged_arms_once(self):
        s, e = Score(), Edit(Chart())
        s.tap(1, 3, 3, crit=True)
        e.add('CHR', 1, 4, 4)
        for lane in (0, 9):
            s.chain((1, 3, 3), (1.5, lane, 3), flick=True)
            s.notes[-2].update(noteBaseType=9)
            e.slide((1, 4, 4), (1.5, lane*4//3, 4), air='AIR')
        # A collapsed short hold is also a strike. Its silent
        # continuation is already sitting on the same tick.
        s.chain((2, 0, 3), (2, 0, 3))
        s.chain((2+1/RES, 0, 3), (2.5, 0, 3))
        s.notes[-2].update(noteBaseType=9)
        e.add('TAP', 2, 0, 4)
        e.hold(2, 2.5, 0, 4)
        p = self.pjsk(s)
        self.assertEqual([(n.tick, len(arms)) for n, arms in shared_heads(p, e.c)], [(384, 2), (768, 1)])
        c = self.again(finish(p, e.c))
        self.assertFalse(c.notes)
        self.assertEqual([(l.ex, l.air, l.points[-1][:2]) for l in c.longs],
                         [(True, 'AIR', (576, 0)), (True, 'AIR', (576, 12)), (False, '', (960, 0))])
        self.assertEqual(self.again(finish(p, c)), c)

    def test_keep_lifts_and_independent_attacks_on_a_shared_head(self):
        s, e = Score(), Edit(Chart())
        for m in (1, 2, 3, 4, 5, 6):
            if m == 1: s.flick(m, 0, 3)
            elif m == 5: s.trace(m, 0, 3)
            else: s.tap(m, 0, 3)
            s.chain((m + (1/RES if m == 6 else 0), 0, 3), (m+.5, 3, 3))
            if m != 3: s.notes[-2].update(noteBaseType=9)
            if m == 6: s.tap(m+1/RES, 0, 3)
            e.add('CHR', m, 0, 4, air='AIR' if m == 1 else '')
            e.slide((m, 0, 3 if m == 4 else 4), (m+.5, 4, 4))
        e.line(2, 0, 2.25)
        p = self.pjsk(s)
        self.assertFalse(list(shared_heads(p, e.c)))
        e.air(1, 0, '')
        self.assertEqual([n.tick for n, arms in shared_heads(p, e.c)], [384])

    def test_fast_guides_leave_a_swipe_off_the_tap_or_release(self):
        s = Score()
        s.tap(1, 0, 3, crit=True)
        s.chain((1.5, 9, 3), (2, 9, 3))
        for m, a, b in ((1, 0, 3), (2, 9, 6)):
            s.chain((m, a, 3), (m+1/64, b, 3), guide=True)
            s.trace(m+1/64, b, 3, crit=True)
        p = self.pjsk(s)
        c = draft(p)[0]
        self.assertEqual([(t, d) for (t, x, w), n, d in guided_swipes(p, c)], [(390, 'R'), (774, 'L')])
        c = self.again(finish(p, c))
        self.assertEqual([(n.tick, n.kind, n.flick) for n in c.notes],
                         [(384, 'CHR', ''), (390, 'FLK', 'R'), (774, 'FLK', 'L')])
        self.assertEqual(c.longs[0].last, 768)
        self.assertFalse(list(guided_swipes(p, c)) or check(c))

    def test_short_guide_checks_exposed_keys_and_preserves_a_landing(self):
        s = Score()
        for m in (1, 2, 3, 4):
            s.tap(m, 0, 6)
            s.chain((m, 0, 6), (m+1/96, 3, 6), guide=True)
            s.trace(m+1/96, 3, 6, crit=True)
        s.tap(2+1/96, 6, 3)
        s.chain((2.75, 3, 6), (3+1/96, 3, 6))
        p = self.pjsk(s)
        e = Edit(Chart())
        for m in (1, 2, 3, 4): e.add('TAP', m, 0, 8)
        e.add('CHR', 2+1/96, 8, 4)
        e.hold(2.75, 3+1/96, 4, 8)
        e.add('FLK', 4+1/96, 8, 4, flick='R')
        self.assertEqual(list(guided_swipes(p, e.c)), [((388, 4, 8), None, 'R')])
        c = self.again(finish(p, e.c))
        self.assertEqual([n.tick for n in c.notes if n.kind == 'FLK'], [4*RES+4])
        self.assertEqual(c.longs[0].last, 3*RES+4)

    def test_headless_branch_shares_the_head_and_keeps_its_path(self):
        s = Score()
        for m in (1, 2, 3):
            s.chain((m, 6, 3), (m+.5, 9, 3), flick=True)
            lag = (2 if m == 3 else 1)/RES
            s.chain((m+lag, 6, 3), (m+.375, 6, 3), (m+.75, 0, 3), flick=True)
            if m != 2: s.notes[-3].update(noteBaseType=9)
        p = self.pjsk(s)
        c = draft(p)[0]
        arm, = late_branches(p, c)
        self.assertEqual(arm.tick, 385)
        bends = arm.points[1:]
        r = self.again(finish(p, c))
        self.assertEqual([l.tick for l in r.longs], [384, 384, 768, 769, 1152, 1154])
        self.assertEqual(r.longs[1].points[1:], bends)
        self.assertTrue(all(l.air == 'AIR' for l in r.longs))
        self.assertFalse(list(late_branches(p, r)))
        self.assertEqual(self.again(finish(p, r)), r)

    def test_fork_from_a_trace_shares_the_gold_head(self):
        s = Score()
        for x in (0, 9): s.chain((1, 5, 2), (1.5, x, 3))
        s.notes[0].update(category=6, noteBaseType=8)
        s.notes[2].update(noteBaseType=9)
        p = self.pjsk(s)
        c = self.again(finish(p, draft(p)[0]))
        self.assertEqual([(l.ex, l.points[-1][1]) for l in c.longs], [(True, 0), (True, 12)])
        self.assertFalse(list(trace_pickups(p, c)))

    def test_trace_head_survives_a_rebuilt_hold_or_sweep(self):
        s = Score()
        s.chain((1, 9, 3), (1.25, 9, 3))
        s.notes[0].update(category=6, noteBaseType=8)
        s.add(1.5, 9, 3, base=11, category=8)
        for i in range(4): s.trace(2 + i/32, i*2, 3)
        s.tap(2, 9, 3)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms))
        e.hold(1, 1.5, 12, 4, air='AIR')
        e.glide(4, (2, 0), (2 + 3/32, 8))
        e.add('TAP', 2, 12, 4)
        self.assertEqual([l.tick for l in trace_pickups(p, e.c)], [RES, 2*RES])
        c = self.again(finish(p, e.c))
        self.assertEqual([(l.kind, l.ex, l.air) for l in c.longs],
                         [('HLD', True, 'AIR'), ('SLD', True, '')])
        self.assertFalse(list(trace_pickups(p, c)))
        self.assertEqual(self.again(finish(p, c)), c)

    def test_trace_pickups_leave_ambiguous_starts_alone(self):
        s = Score()
        e = Edit(Chart())
        for m in range(1, 7):
            s.trace(m, 3, 3)
            e.hold(m, m+.25, 4, 4 if m != 1 else 3)
        s.tap(2, 4, 2)
        s.chain((3, 3, 3), (3.25, 3, 3))
        e.add('CHR', 4, 4, 4)
        e.slide((5, 4, 4), (5.25, 8, 4), ex=True)
        s.tap(6 - 2/RES, 3, 3)
        p = self.pjsk(s)
        self.assertFalse(list(trace_pickups(p, e.c)))
        c = self.again(finish(p, e.c))
        self.assertEqual([l.kind for l in c.longs if l.ex], ['SLD'])

    def test_contact_heads_keep_their_colour_across_silent_changes(self):
        s = Score()
        s.chain((1, 0, 3), (1.25, 3, 3))
        s.notes[0].update(category=6, noteBaseType=8)
        s.notes[1].update(noteBaseType=12)
        s.chain((1.25, 3, 3), (1.5, 6, 3))
        s.notes[2].update(noteBaseType=9)
        s.chain((2, 3, 3), (2.25, 3, 3))
        s.notes[-2].update(category=6, noteBaseType=8)
        s.chain((3, 3, 3), (3.25, 3, 3), crit=True)
        p = self.pjsk(s)
        c = self.again(finish(p, draft(p)[0]))
        self.assertEqual([(l.kind, l.ex, l.last) for l in c.longs],
                         [('SLD', True, 576), ('HLD', True, 864), ('HLD', False, 1248)])

    def test_swipe_protects_overlapping_heads_only_within_one_step(self):
        s = Score(bpm=250)
        s.trace(1, 3, 3)
        s.chain((1, 0, 3), (1.25, 0, 3))
        s.chain((1.0625, 4, 3), (1.25, 7, 3))
        s.chain((1.0625, 9, 3), (1.25, 9, 3))
        s.trace(2, 3, 3)
        s.chain((2 + 25/384, 3, 3), (2.25, 3, 3))
        e = Edit(draft(self.pjsk(s))[0])
        # A simultaneous rub, an adjacent pickup and a later strike
        # retain their timings. The 60 ms arrival gets a gold head.
        e.add('FLK', 1, 0, 4)
        self.assertEqual([t for t, msg in check(e.c) if 'on a FLK path' in msg], [408])
        self.assertEqual(guard(e.c), 1)
        self.assertEqual(guard(e.c), 0)
        self.assertEqual([l.ex for l in self.again(e.c).longs], [False, True, False, False])
        self.assertFalse(any('on a FLK path' in msg for _, msg in check(e.c)))

    def test_trace_head_on_a_dotted_strip_is_not_a_new_attack(self):
        s = Score(bpm=200)
        s.chain((1, 3, 3), (1.25, 3, 3))
        s.chain((1.3125, 3, 3), (1.5, 3, 3))
        s.notes[-2].update(category=6, noteBaseType=8)
        p = self.pjsk(s)
        self.assertFalse(p.longs[0].trace_head)
        self.assertTrue(p.longs[1].trace_head)
        e = Edit(Chart(bpms=p.bpms))
        e.hold(1, 1.25, 4, 4)
        e.hold(1.3125, 1.5, 4, 4, ex=True)
        c = self.again(e.c)
        self.assertEqual(list(trace_restarts(p, c)), [(504, 4, 4)])
        joined = Edit(Chart(bpms=p.bpms))
        joined.slide((1, 4, 4), (1.3125, 4, 4), (1.5, 4, 4))
        self.assertFalse(list(trace_restarts(p, self.again(joined.c))))
        self.assertFalse(missing(p, joined.c))
        s.notes[-2].update(category=1, noteBaseType=2)
        self.assertFalse(list(trace_restarts(self.pjsk(s), c)))

    def test_trace_head_review_leaves_separate_gestures_alone(self):
        s = Score()
        s.chain((1, 3, 3), (1.25, 3, 3))
        s.chain((1.3125, 3, 3), (1.5, 3, 3))
        s.notes[-2].update(category=6, noteBaseType=8)
        p = self.pjsk(s)
        for bpm, x, air, swipe in ((120, 4, '', False), (200, 1, '', False),
                                    (200, 4, 'AIR', False), (200, 4, '', True)):
            with self.subTest(bpm=bpm, x=x, air=air, swipe=swipe):
                e = Edit(Chart(bpms=[(0, bpm)]))
                e.hold(1, 1.25, x, 4, air=air)
                if swipe: e.add('FLK', 1.28125, 7, 3)
                e.hold(1.3125, 1.5, 4, 4, ex=True)
                self.assertFalse(list(trace_restarts(p, self.again(e.c))))

    def test_demo(self):
        p = self.pjsk(demo())
        c, left = draft(p); guard(c); c = self.again(c)
        self.assertEqual(missing(p, c), [])
        self.assertEqual(len(left), 1)
        line, = c.lines   # off the flick at 1.5, down on the tap at 2
        self.assertEqual((line.points[0][0], line.points[-1][0]), (1.5 * RES, 2 * RES))
        # the stair of six traces 0.04 s apart: dense flicks, one SLIDE through them
        self.assertEqual([n for n in c.notes if 2.2 * RES < n.tick < 2.5 * RES], [])
        sweep, = [l for l in c.longs if 2.2 * RES < l.tick < 2.5 * RES]
        self.assertEqual((sweep.kind, len(sweep.points)), ('SLD', 6))
        self.assertTrue(all(b[1] + b[2] == a[1] for a, b in zip(sweep.points, sweep.points[1:])), 'side by side')

    def test_two_key_critical_traces_do_not_break_a_sweep(self):
        # Two-lane traces map to 2 or 3 keys depending on the lane.
        s = Score(bpm=250)
        s.tap(1, 0, 2, crit=True)
        for i in range(1, 6): s.trace(1 + i / 24, 2 * i, 2, crit=True)
        s.tap(1.125, 0, 2)
        s.trace(2, 2, 2, crit=True)
        c = self.again(draft(self.pjsk(s))[0])
        slide, = c.longs
        self.assertEqual([(t, x, w) for t, x, w, _ in slide.points],
                         [(RES + 16 * i, x, w) for i, (x, w) in enumerate(
                             [(0, 3), (3, 2), (5, 3), (8, 3), (11, 2), (13, 3)])])
        self.assertEqual([(n.tick, n.kind) for n in c.notes], [(432, 'TAP'), (768, 'TAP')])

    def test_curved_slides_keep_both_bends_and_one_step(self):
        s = Score()
        s.chain((1, 0, 3, 1), (1.125, 3, 3))
        s.chain((1.125, 3, 3, 2), (1.25, 6, 3))
        s.tap(2, 8)
        p = self.pjsk(s)
        c, _ = draft(p)
        a, b = c.longs
        self.assertEqual(a.last, b.tick)
        self.assertEqual(list(slide_links(c)), [(a, b)])
        self.assertTrue(any('SLIDE starts on a SLIDE tail' in msg for _, msg in check(c)))
        before = a.points[:-1] + b.points
        result = self.again(finish(p, c))
        l, = result.longs
        self.assertEqual(l.points, before)
        self.assertEqual([t for t, _, _, v in l.points if v], [384, 432, 480])
        self.assertEqual(missing(p, result), [])
        self.assertEqual(list(slide_links(result)), [])

    def test_short_gaps_become_one_path_with_the_original_attack_and_lift(self):
        s = Score(bpm=200)
        for m, x, y in ((1, 0, 4), (1.15625, 4, 8), (1.3125, 7, 3)):
            s.chain((m, x, 3), (m + .125, y, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        c.longs[0].ex = True
        c.longs[-1].air = 'AUL'
        result = self.again(finish(p, c))
        l, = result.longs
        self.assertEqual((l.ex, l.air), (True, 'AUL'))
        self.assertEqual([t for t, _, _, v in l.points if v], [384, 444, 504, 552])
        self.assertEqual(self.again(finish(p, result)), result)

    def test_visible_sixteenth_rests_keep_the_three_original_attacks(self):
        # magic number m29: the 125 ms rests are easy to read.
        s = Score(bpm=120)
        for i in range(3):
            m = 1 + i * 3/16
            s.chain((m, i*3, 3), (m + 1/8, i*3 + 3, 3))
        s.tap(1.125, 6, 3)
        p = self.pjsk(s)
        c, _ = draft(p)
        self.assertEqual(list(slide_links(c)), [])
        result = self.again(finish(p, c))
        self.assertEqual([(l.tick, l.last, l.points[0][1]) for l in result.longs],
                         [(384, 432, 0), (456, 504, 4), (528, 576, 8)])
        self.assertEqual([(n.tick, n.cell) for n in result.notes], [(432, 8)])
        self.assertEqual(missing(p, result), [])
        self.assertEqual(self.again(finish(p, self.again(result))), result)

    def test_a_hand_change_keeps_the_critical_head_and_the_entire_bend(self):
        s = Score()
        s.chain((1, 0, 12), (1.25, 9, 3))
        s.notes[-1]['noteBaseType'] = 12
        s.chain((1.25, 0, 12, 1), (1.75, 0, 3), flick=True, crit=True)
        p = self.pjsk(s)
        held = self.again(finish(p, draft(p)[0]))
        self.assertEqual(list(covered_pickups(p, held)), [(480, 0, 16, 12, 4)])
        e = Edit(draft(p)[0], offset=2, source=p)
        tip, curve = e.c.longs
        shape = curve.points[1:]
        x, w = curve.at(482)
        e.handoff(3.25, 0, 12)
        a, b = self.again(finish(p, e.c)).longs
        self.assertEqual(a.points, tip.points)
        self.assertEqual(b.points[0], (480, 0, 12, True))
        self.assertEqual(b.points[1], (482, round(x, 3), round(w, 3), False))
        self.assertEqual(b.points[2:], shape)
        self.assertTrue(b.ex and b.air)
        self.assertEqual(list(covered_pickups(p, e.c)), [])
        self.assertFalse(missing(p, e.c))

    def test_a_hand_change_cannot_take_a_trace_or_a_live_key(self):
        s = Score()
        s.chain((1, 0, 12), (1.25, 0, 3))
        s.notes[-1]['noteBaseType'] = 12
        s.chain((1.25, 0, 9), (1.5, 9, 3))
        s.notes[-2]['noteBaseType'] = 4
        p = self.pjsk(s)
        self.assertFalse(list(covered_pickups(p, finish(p, draft(p)[0]))))
        e = Edit(draft(p)[0], source=p)
        with self.assertRaises(ValueError): e.handoff(1.25, 4, 8)
        p.longs[1].trace_head = False
        for x, w in ((3, 9), (4, 9), (4, 1)):
            with self.assertRaises(ValueError): e.handoff(1.25, x, w)
        e.c.longs[1].points.insert(1, (482, 4, 9, False))
        e.handoff(1.25, 4, 8)
        a, b = self.again(finish(p, e.c)).longs
        self.assertEqual(b.points[:2], [(480, 4, 8, True), (482, 4, 9, False)])

    def test_alternating_attacks_do_not_join_across_the_other_hand(self):
        s = Score(bpm=170)
        for i in range(8):
            s.chain((1 + i/16, 0, 12), (1 + (i+1)/16, 0 if i % 2 else 9, 3))
            if i < 7: s.notes[-1]['noteBaseType'] = 12
        p = self.pjsk(s)
        e = Edit(draft(p)[0], source=p)
        for i in range(1, 8): e.handoff(1 + i/16, 0 if i % 2 else 4, 12)
        c = self.again(finish(p, e.c))
        self.assertEqual([l.tick for l in c.longs], [384 + 24*i for i in range(8)])
        self.assertTrue(all(l.last - l.tick == 24 for l in c.longs))
        self.assertEqual(self.again(finish(p, c)), c)

    def test_separate_chord_after_the_final_trace(self):
        s = Score(bpm=180)
        s.tap(1, 3, 3, crit=True)
        s.trace(1.125, 6, 3)
        for x in (0, 3, 6, 9):
            s.chain((1.1875, x, 3), (1.375, x+1, 2))
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.cut(1, 4)
        e.cut(1.125, 8)
        e.slide((1, 4, 4), (1.125, 8, 4), ex=True)
        c = self.again(finish(p, e.c))
        self.assertEqual([l.tick for l in c.longs], [384, 456, 456, 456, 456])
        self.assertEqual(c.longs[0].last, 432)
        self.assertFalse(list(merged_chords(p, c)))
        old = self.again(finish(None, c))
        self.assertEqual(missing(p, old), [])
        self.assertEqual(list(merged_chords(p, old)), [(456, 8, 4)])

    def test_a_wide_attack_after_a_narrow_trace_has_its_own_head(self):
        s = Score(bpm=200)
        s.trace(1, 9, 3)
        s.trace(1.25, 0, 3)
        s.chain((1.3125, 0, 12), (1.75, 6, 3), crit=True)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms))
        e.slide((1, 12, 4), (1.25, 0, 4), ex=True)
        e.slide((1.3125, 0, 16), (1.75, 8, 4), ex=True)
        r = self.again(finish(p, e.c))
        self.assertEqual([(l.tick, l.last) for l in r.longs], [(384, 480), (504, 672)])
        self.assertFalse(missing(p, r))

    def test_a_slowdown_leaves_the_rest_before_a_new_trace(self):
        s = Score(bpm=150, speeds=[(0, .5)])
        s.chain((1, 11, 1), (1.375, 8, 4))
        s.chain((1.375, 4, 4), (1.5, 4, 4))
        s.trace(1.5, 11, 1)
        s.trace(1.9375, 0, 1)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms, sfl=p.sfl))
        e.slide((1, 14, 2), (1.375, 11, 5))
        e.hold(1.375, 1.5, 5, 6)
        e.slide((1.5, 14, 2), (1.9375, 0, 2), ex=True)
        self.assertEqual(len(list(slide_links(e.c))), 1)
        self.assertEqual([l.tick for l in self.again(finish(p, e.c)).longs], [384, 528, 576])

    def test_strike_at_release_marks_the_rest_before_a_moving_attack(self):
        # The tap is clear of the first tip and reaches into the
        # next head. The second head can also be a trace instead.
        for trace, count in ((False, 2), (True, 1)):
            s = Score(bpm=180)
            s.chain((1, 3, 3), (1.125, 0, 3))
            s.tap(1.125, 3, 9)
            s.chain((1.1875, 1, 3), (1.3125, 4, 3))
            if trace: s.notes[-2].update(category=6, noteBaseType=8)
            p = self.pjsk(s)
            c = self.again(finish(p, draft(p)[0]))
            self.assertEqual(len(c.longs), count)
            self.assertEqual([(n.tick, n.cell) for n in c.notes], [(432, 4)])
            self.assertEqual(self.again(finish(p, c)), c)

    def test_sustained_slides_also_keep_a_visible_eighth_rest(self):
        s = Score(bpm=240)
        for m, length, left, right in ((1, .25, 3, 3), (2, .25, 3, 5),
                                       (3, .125, 3, 3), (4, .25, 5, 3)):
            s.chain((m, 0, 3), (m + length, left, 3))
            s.chain((m + length + .125, right, 3), (m + 2*length + .125, 9, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        self.assertEqual(list(slide_links(c)), [])
        self.assertEqual(len(self.again(finish(p, c)).longs), 8)

    def test_early_master_keeps_distinct_heads_but_append_uses_new_rules(self):
        s = Score(bpm=180)
        s.chain((1, 0, 3), (1.25, 3, 3))
        s.chain((1.3125, 3, 3), (1.5, 6, 3))
        s.chain((2, 0, 3), (2.25, 3, 3))
        s.chain((2.25, 6, 3), (2.5, 9, 3))
        # An early song, a later low ID, and two charts from
        # opposite sides of the September 30 boundary.
        for name, count in (('0161_master', 4), ('0161_append', 2),
                            ('0341_master', 2), ('0366_master', 2),
                            ('0415_master', 4), ('0415_append', 2)):
            with self.subTest(name=name):
                source = self.dir / (name + '.json')
                source.write_text(json.dumps(s.json()))
                p = load_pjsk(source)
                c = finish(p, draft(p)[0])
                out = source.with_suffix('.c2s')
                save_c2s(c, out)
                result = load_c2s(out)
                self.assertEqual(len(result.longs), count)
                self.assertEqual(list(lost_attacks(p, result)), [])
                self.assertEqual(list(slide_links(result)), [])
                self.assertFalse(any('edge to edge' in msg for _, msg in check(result)))

    def test_step_cannot_replace_an_original_early_master_head(self):
        s = Score(bpm=120)
        s.chain((1, 0, 3), (1.125, 3, 3))
        s.chain((1.1875, 3, 3), (1.3125, 6, 3))
        p = self.pjsk(s)
        e = Edit(Chart())
        e.slide((1, 0, 4), (1.1875, 4, 4), (1.3125, 8, 4))
        self.assertEqual(missing(p, e.c), [])
        p.name = '0161_master'
        self.assertEqual(list(lost_attacks(p, e.c)), [(456, 4, 4)])
        p.name = '0161_append'
        self.assertEqual(list(lost_attacks(p, e.c)), [])

    def test_a_sixteenth_can_be_long_enough_to_release(self):
        s = Score(bpm=80)
        s.chain((1, 0, 3), (1.125, 3, 3))
        s.chain((1.1875, 3, 3), (1.3125, 6, 3))
        p = self.pjsk(s)
        self.assertEqual(len(finish(p, draft(p)[0]).longs), 2)

    def test_wide_step_carries_the_trace_beside_the_following_head(self):
        s = Score()
        s.chain((1, 4, 3), (1.25, 0, 12))
        s.trace(1.25, 5, 7, crit=True)
        s.chain((1.25, 0, 4), (1.5, 4, 4))
        p = self.pjsk(s)
        c = self.again(finish(p, draft(p)[0]))
        l, = c.longs
        self.assertIn((480, 0, 16, True), l.points)
        self.assertEqual(l.at(482), (0, 5))
        self.assertEqual(missing(p, c), [])
        self.assertFalse(c.notes)

    def test_adjacent_hands_holds_and_real_gaps_remain_separate(self):
        s = Score()
        s.chain((1, 0, 3), (1.25, 1, 3))
        s.chain((1.25, 4, 3), (1.5, 6, 3))
        s.chain((1.625, 6, 3), (1.75, 4, 3))
        s.chain((1.75, 4, 3), (2, 4, 3))
        p = self.pjsk(s)
        result = self.again(finish(p, draft(p)[0]))
        self.assertEqual([l.kind for l in result.longs], ['SLD', 'SLD', 'SLD', 'HLD'])
        self.assertEqual(list(slide_links(result)), [])

    def test_diagonals_meeting_at_one_corner_get_a_single_step(self):
        # 0022 MASTER m22 and m39: the swipes keep going through
        # the centre, although the old tips have no shared key.
        for lo, hi in [(0, 9), (9, 0)]:
            s = Score()
            s.chain((1, lo, 3), (1.25, 3 if lo == 0 else 6, 3))
            s.chain((1.25, 6 if lo == 0 else 3, 3), (1.5, hi, 3))
            p = self.pjsk(s)
            c, _ = draft(p)
            a, b = c.longs
            a.ex, b.air = True, 'AIR'
            self.assertTrue(any('edge to edge' in msg for _, msg in check(c)))
            l, = self.again(finish(p, c)).longs
            self.assertEqual(l.points, [(384, lo*4//3, 4, True), (480, 6, 4, True),
                                        (576, hi*4//3, 4, True)])
            self.assertTrue(l.ex)
            self.assertEqual(l.air, 'AIR')

    def test_diagonal_contact_keeps_an_air_landing_and_staggered_chord(self):
        s = Score()
        s.flick(1, 6, 3)
        s.chain((1, 0, 3), (1.25, 3, 3))
        s.chain((1.25, 6, 3), (1.5, 9, 3))
        s.chain((2, 9, 3), (2.25, 6, 3))
        s.chain((2.25, 3, 3), (2.5, 0, 3), flick=True)
        s.chain((2.3125, 6, 3), (2.5, 9, 3), flick=True)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.line(1, 8, 1.25, 8)
        c = self.again(finish(p, e.c))
        self.assertEqual([l.tick for l in c.longs], [384, 480, 768, 864, 888])
        self.assertEqual([l.last for l in c.longs if l.air], [960, 960])
        self.assertFalse(any('edge to edge' in msg for _, msg in check(c)))

    def test_diagonal_contact_keeps_a_marked_critical_attack_beside_a_release(self):
        s = Score()
        for m in (1, 2, 3):
            s.chain((m, 9, 3), (m+.25, 6, 3))
            if m == 3: s.notes[-1].update(noteBaseType=12)
            s.chain((m+.25, 3, 3), (m+.5, 0, 3), crit=m != 2)
        p = self.pjsk(s)
        c = draft(p)[0]
        for l in c.longs: l.ex = True
        c = self.again(finish(p, c))
        self.assertEqual([l.tick for l in c.longs], [384, 480, 768, 1152])
        self.assertTrue(c.longs[1].ex)
        self.assertFalse(c.notes)

    def test_tap_beside_a_continuous_slide_can_take_the_landing(self):
        s = Score()
        s.flick(1, 0, 3)
        s.chain((1, 9, 3), (1.25, 6, 3))
        s.notes[-1].update(noteBaseType=12)
        s.chain((1.25, 3, 3), (1.5, 0, 3))
        s.notes[-2].update(noteBaseType=9)
        s.tap(1.25, 3, 6, crit=True)
        p = self.pjsk(s)
        e = Edit(draft(p)[0])
        e.place(1.25, 4, 4, 2)
        e.line(1, 0, 1.25, 4)
        c = self.again(finish(p, e.c))
        l, = c.longs
        self.assertEqual(l.at(480), (6, 4))
        self.assertEqual(c.lines[0].points[-1][:3], (480, 4, 2))

    def test_touching_eased_arcs_keep_their_original_easing(self):
        # At half-time the first arc has travelled one quarter
        # of the way, even after extending its reach to the step.
        s = Score()
        s.chain((1, 0, 3, 2), (1.25, 3, 3))
        s.chain((1.25, 6, 3, 1), (1.5, 9, 3))
        p = self.pjsk(s)
        l, = self.again(finish(p, draft(p)[0])).longs
        self.assertEqual(l.at(432), (1.5, 4))
        self.assertEqual(l.at(528), (10.5, 4))
        self.assertEqual([q for q in l.points if q[3]], [
            (384, 0, 4, True), (480, 6, 4, True), (576, 12, 4, True)])

    def test_three_diagonals_preserve_all_steps_and_avoid_a_tap(self):
        # 0183 MASTER m24: a neighbouring tap must stay clear of
        # the stretched approach. The last bend stays sharp.
        s = Score()
        s.tap(1.1875, 5, 3)
        e = Edit(Chart())
        e.add('TAP', 1.1875, 7, 4)
        e.slide((1, 0, 4), (1.25, 4, 4))
        e.slide((1.25, 8, 4), (1.375, 12, 4), (1.5, 8, 4))
        e.slide((1.5, 4, 4), (1.75, 0, 4))
        c = self.again(finish(self.pjsk(s), e.c))
        l, = c.longs
        self.assertLessEqual(sum(l.at(456)), 7)
        self.assertEqual([(t, x) for t, x, _, v in l.points if v],
                         [(384, 0), (480, 6), (528, 12), (576, 6), (672, 0)])
        self.assertTrue(all(w == 4 for _, _, w, _ in l.points))

    def test_corner_join_waits_for_the_real_tap_beside_it(self):
        # 0100 APPEND m41: a real tap provided the second head.
        s = Score()
        s.tap(1.25, 6, 3, crit=True)
        p = self.pjsk(s)
        e = Edit(Chart())
        e.slide((1, 0, 4), (1.25, 4, 4))
        e.slide((1.25, 8, 4), (1.5, 12, 4), ex=True)
        self.assertEqual(len(finish(p, e.c).longs), 2)
        e.add('CHR', 1.25, 10, 2)
        c = self.again(finish(p, e.c))
        self.assertEqual(len(c.longs), 1)
        self.assertEqual(c.notes, [Note('CHR', 480, 10, 2)])
        self.assertEqual(missing(p, c), [])

    def test_edge_contacts_that_are_two_different_hands(self):
        for case in ('lift', 'line', 'reverse', 'pulse', 'fan', 'flick'):
            e = Edit(Chart())
            e.slide((1, 0, 4), (1.25, 4, 4), air='AIR' if case == 'lift' else '')
            end = {'reverse': (4, 4), 'pulse': (8, 8)}.get(case, (12, 4))
            e.slide((1.25, 8, 4), (1.5, *end))
            if case == 'line': e.line(1.25, 5, 1.5)
            if case == 'fan': e.slide((1.25, 8, 4), (1.5, 9, 3))
            if case == 'flick': e.add('FLK', 1.25, 5, 6)
            count = len(e.c.longs)
            self.assertEqual(len(finish(None, e.c).longs), count, case)

    def test_a_pulsing_strip_stays_centred_at_a_sensor_boundary(self):
        s = Score()
        for i, lane in enumerate((0, 3, 6, 9)):
            m = i+1
            s.chain((m, lane, 3), (m+3/RES, lane+1, 1), (m+6/RES, lane, 3),
                    (m+9/RES, lane+1, 1), (m+.25, lane, 3))
            s.tap(m+.3125, lane, 3)
        s.chain((5, 0, 3), (5+3/RES, 1, 1), (5.25, 0, 3))
        s.tap(5.3125, 9, 3)
        s.tap(5.5, 0, 3)
        p = self.pjsk(s)
        c = self.again(draft(p)[0])
        self.assertEqual([t for t, msg in check(c) if 'rounding moves' in msg], [384, 768, 1152, 1536])
        outside = c.longs[-1].points.copy()
        c = self.again(finish(p, c))
        self.assertEqual(len(c.longs), 5)
        for arm, mid in zip(c.longs, (2, 6, 10, 14)):
            self.assertEqual([w for _, _, w, _ in arm.points], [4, 1.334, 4, 1.334, 4])
            for t, x, w, _ in arm.points: self.assertAlmostEqual(x+w/2, mid)
        self.assertEqual(c.longs[-1].points, outside)
        self.assertFalse(any('rounding moves' in msg for _, msg in check(c)))
        self.assertEqual(self.again(finish(p, c)), c)

    def test_a_taper_at_the_wall_stays_inside_after_rounding(self):
        s = Score()
        s.chain((1, 9, 3), (1.25, 4, 4))
        c, _ = draft(self.pjsk(s))
        strip, = c.longs
        points = [(480, 5, 6, True), (398, 10.22, 5.78, False), (384, 12, 4, True)]
        strip.points = approach(points, 8, 3, [])[::-1]
        self.assertEqual(self.again(c).longs[0].points[1], (398, 10.658, 5.342, False))
        self.assertFalse(any('outside the slider' in msg for _, msg in check(c)))
        strip.points[1] = (398, 10.658, 5.343, False)
        self.assertTrue(any('outside the slider' in msg for _, msg in check(self.again(c))))

    def test_a_slow_scroll_can_hide_a_same_key_gap(self):
        s = Score()
        s.chain((1, 0, 3), (1.25, 3, 3))
        s.chain((1.359375, 3, 3), (1.5, 6, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        self.assertEqual(list(slide_links(c)), [])
        c.sfl = [(480, 42, .5)]
        self.assertEqual(len(list(slide_links(c))), 1)
        self.assertEqual(len(self.again(finish(p, c)).longs), 1)

    def test_a_side_tap_stays_clear_when_a_slide_opens_across_it(self):
        s = Score()
        s.chain((1, 0, 2), (1.25, 0, 3))
        s.chain((1.25, 0, 6), (1.5, 0, 3))
        s.tap(1.25, 3, 3)
        p = self.pjsk(s)
        result = self.again(finish(p, draft(p)[0]))
        l, = result.longs
        self.assertEqual(l.at(480), (0, 4))
        self.assertEqual(l.at(482), (0, 8))
        self.assertEqual(result.notes, [Note('TAP', 480, 4, 4)])

    def test_branch_keeps_the_other_hand_and_a_lift_protects_its_release(self):
        s = Score()
        s.chain((1, 0, 3), (1.125, 3, 6))
        s.chain((1.125, 3, 3), (1.25, 0, 3))
        s.chain((1.125, 6, 3), (1.25, 9, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        c.longs[0].air = 'AUL'
        self.assertEqual(len(finish(p, c).longs), 3)
        c.longs[0].air = ''
        result = self.again(finish(p, c))
        self.assertEqual(len(result.longs), 2)
        self.assertEqual({l.points[-1][1:3] for l in result.longs}, {(0, 4), (12, 4)})

    def test_lift_and_outward_flick_are_a_different_hand(self):
        s = Score()
        s.chain((1, 0, 3), (1.25, 4, 3))
        s.chain((1.28125, 2, 3), (1.5, 0, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        c.longs[0].air = 'AUR'
        c.notes.append(Note('FLK', 486, 8, 4, flick='R'))
        self.assertEqual(list(slide_links(c)), [])
        self.assertEqual(len(self.again(finish(p, c)).longs), 2)

    def test_an_early_pickup_and_an_air_on_an_internal_step_need_review(self):
        s = Score()
        s.chain((1, 0, 3), (1.25, 4, 3))
        s.chain((1.25 - 3/RES, 5, 3), (1.5, 8, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        self.assertEqual(len(list(overlapping_tips(c))), 1)
        self.assertTrue(any('3 ticks before' in msg for _, msg in check(c)))
        c.longs[0].air = 'AIR'
        c.longs[1].points[0] = c.longs[0].points[-1]
        self.assertTrue(any('without its release' in msg for _, msg in check(self.again(c))))

    def test_straight_guide_carries_alternating_trace_widths(self):
        # A single four-key sweep, sampled with tiles three and two
        # lanes wide. No dents or changes of width between the ends.
        s = Score(bpm=200)
        s.chain((1, 0, 3), (1.25, 9, 3), guide=True)
        for i, x in enumerate((0, 2, 3, 5, 6, 8, 9)): s.trace(1 + i/24, x, 3 - i % 2)
        p = self.pjsk(s)
        l, = self.again(finish(p, draft(p)[0])).longs
        self.assertEqual(l.points, [(384 + 16*i, 2*i, 4, i in (0, 3, 6)) for i in range(7)])

    def test_a_trace_crossing_a_real_slide_does_not_mark_its_curve(self):
        s = Score()
        s.chain((1, 0, 3, 1), (1.25, 8, 3))
        s.trace(1.125, 6, 3)
        s.trace(1.25, 8, 3)
        p = self.pjsk(s)
        e = Edit(Chart())
        e.slide((1, 0, 4), (1.125, 8, 4, False), (1.25, 11, 4))
        self.assertEqual(list(sweep_relays(p, e.c)), [])

    def test_sweep_edges_meet_at_the_turn(self):
        # Two-key and three-key tiles belong to one even-width stroke.
        s = Score(bpm=200)
        s.tap(1, 0, 2)
        for i, x in enumerate((2, 4, 6, 8, 10, 8, 6, 4, 2, 0), 1):
            s.trace(1 + i/24, x, 2)
        s.tap(2, 8)
        p = self.pjsk(s)
        c, _ = draft(p)
        self.assertEqual(len(list(sweep_paths(p, c))), 1)
        c.longs[0].ex, c.longs[0].air = True, 'AUL'
        chart = self.again(finish(p, c))
        l, = chart.longs
        self.assertEqual(l.points, [(RES + 16*i, round(2.6 * min(i, 10-i), 3), 3, i in (0, 5, 10))
                                    for i in range(11)])
        self.assertEqual((l.ex, l.air), (True, 'AUL'))
        self.assertEqual((missing(p, chart), list(sweep_paths(p, chart))), ([], []))

    def test_sweep_samples_the_guide_without_losing_trace_ticks(self):
        s = Score(bpm=200)
        s.chain((1, 0, 3, 1), (1 + 1/6, 8, 3), guide=True)
        for i, x in enumerate((0, 4, 6, 7, 8)): s.trace(1 + i/24, x, 3)
        s.tap(2, 8)
        p = self.pjsk(s)
        c = self.again(finish(p, draft(p)[0]))
        l, = c.longs
        self.assertTrue({n.tick for n in p.notes if n.trace} <= {q[0] for q in l.points})
        self.assertEqual([q for q in l.points[1:-1] if q[3]], [(RES + 32, 8, 4, True)])
        # Follow the eased guide up to the integral step, not a straight chord.
        self.assertAlmostEqual(l.at(RES + 16)[0], 4.75 * 8 / (8 + 1/6), places=3)
        self.assertGreater(len(l.points), 5)
        self.assertEqual(missing(p, c), [])

    def test_step_follows_the_line_even_without_intermediate_control_points(self):
        # Brand New Day APPEND m0: two straight guides side by side.
        s = Score()
        e = Edit(Chart())
        for m, x in ((0, 8), (.25, 6)):
            s.tap(m, x, 4)
            for i in range(1, 7): s.trace(m + i/24, x - i, 4)
            a = 11 if not m else 8
            e.slide((m, a, 5), (m + .25, a - 8, 5))
        p = self.pjsk(s)
        self.assertEqual(len(list(sweep_relays(p, e.c))), 2)
        c = self.again(finish(p, e.c))
        self.assertEqual(list(sweep_relays(p, c)), [])
        left, right = c.longs
        for l, x in ((left, 11), (right, 8)):
            self.assertEqual(l.points, [(l.tick + 16*i, round(x - 8*i/6, 3), 5, i in (0, 3, 6))
                                        for i in range(7)])

    def test_fractional_step_keeps_both_edges_parallel(self):
        s = Score()
        s.tap(1, 3, 5)
        s.trace(1 + 4/RES, 5, 5)
        s.trace(1 + 8/RES, 7, 5)
        e = Edit(Chart())
        e.slide((1, 4, 7), (1 + 4/RES, 6.5, 7, False), (1 + 8/RES, 9, 7))
        c = self.again(finish(self.pjsk(s), e.c))
        self.assertEqual(c.longs[0].points[1], (RES + 4, 7, 7, True))

    def test_a_turn_at_every_trace_stays_sharp(self):
        s = Score(bpm=200)
        run = [(1 + i/24, x, 3, 1) for i, x in enumerate((1, 4, 1, 4, 1))]
        s.chain(*run, guide=True)
        for t, x, w, _ in run: s.trace(t, x, w)
        s.tap(2, 8)
        p, e = self.pjsk(s), Edit(Chart())
        e.slide(*((m, 1 if i % 2 == 0 else 5, 4, i in (0, 4))
                  for i, (m, *_) in enumerate(run)))
        self.assertEqual(list(sweep_paths(p, e.c)), [])

    def test_sweep_skips_real_slides_and_preserves_visible_nodes(self):
        s = Score(bpm=200)
        s.tap(1, 0, 3)
        for i in range(1, 5): s.trace(1 + i/24, i, 3)
        s.tap(2, 8)
        p = self.pjsk(s)
        c, _ = draft(p)
        l, = c.longs
        l.points[2] = (*l.points[2][:3], True)
        visible = [q for q in l.points if q[3]]
        fit, = list(sweep_paths(p, c))
        self.assertEqual([q for q in fit[1] if q[3]], visible)
        s.chain((1, 0, 3), (1 + 1/6, 4, 3))
        self.assertEqual(list(sweep_paths(self.pjsk(s), c)), [])
        l.points[1] = (RES + 16, 1.5, 4, False)
        self.assertEqual(list(sweep_paths(p, c)), [])  # shaped by hand

    def test_drafting_keeps_repeated_trace_samples_in_the_source(self):
        s = Score()
        s.tap(1, 0, 3)
        s.trace(1 + 1/24, 0, 3)
        s.tap(2, 8)
        p = self.pjsk(s)
        draft(p)
        self.assertEqual(p, self.pjsk(s))

    def test_the_file_keeps_everything(self):
        c, _ = draft(self.pjsk(demo()))
        once = self.again(c); text = (self.dir / 'chart.c2s').read_text()
        self.again(once)
        self.assertEqual((self.dir / 'chart.c2s').read_text(), text)

    def test_a_plain_trace_on_the_end_of_a_hold_is_the_end(self):
        for more, kinds in (({}, []), ({'width': 6}, ['FLK'])):
            s = Score(); s.chain((1, 1, 3), (1.5, 1, 3)); s.trace(1.5, 1, **{'width': 3, **more}); s.tap(2, 8)
            # An end nobody judges is where a trace is a note of its own, if it is another one.
            s.notes[1]['noteBaseType'] = 12
            c, _ = draft(self.pjsk(s))
            self.assertEqual([n.kind for n in c.notes if n.tick == 1.5 * RES], kinds, more)

    def test_converging_tails_need_no_new_press_for_a_critical_trace(self):
        # 0135 APPEND m22-25: HOLD + SLIDE, then two SLIDEs, and
        # a genuine tap beside the shared critical trace each time.
        for lane, width in ((9, 3), (10, 2)):
            s = Score()
            for start in (6, 9):
                s.chain((1, start, 3), (1.125, lane, width))
                s.notes[-1]['noteBaseType'] = 12
            s.trace(1.125, lane, width, crit=True)
            s.tap(1.125, 3, 3)
            p = self.pjsk(s)
            c, _ = draft(p)
            self.assertEqual([(n.kind, covered) for n, covered in tail_traces(p, c)], [('CHR', True)])
            ends = [l.points[-1] for l in c.longs]
            c = self.again(finish(p, c))
            self.assertEqual([(n.kind, n.cell) for n in c.notes], [('TAP', 4)])
            self.assertEqual([l.points[-1] for l in c.longs], ends)
            self.assertEqual(list(tail_traces(p, c)), [])
            self.assertEqual(missing(p, c), [])

    def test_tail_trace_can_be_narrowed_or_split_across_two_releases(self):
        # A two-key critical trace becomes a TAP. A wide trace can be
        # covered by two disjoint hands meeting in the middle.
        for lane, width in ((5, 2), (3, 6)):
            s = Score()
            for x in (3, 6):
                s.chain((1, x, 3), (1.5, x, 3))
                s.notes[-1]['noteBaseType'] = 12
            s.trace(1.5, lane, width, crit=True)
            p = self.pjsk(s)
            c, _ = draft(p)
            self.assertEqual(len(c.notes), 1)
            if width == 6: c.notes[0].width -= 1
            self.assertEqual(finish(p, c).notes, [])
            self.assertEqual(len(c.longs), 2)

    def test_partial_trace_at_release_is_reviewed_and_real_attacks_stay(self):
        s = Score()
        s.chain((1, 3, 3), (1.5, 3, 3))
        s.notes[-1]['noteBaseType'] = 12
        s.trace(1.5, 0, 6)
        s.chain((2, 3, 3), (2.5, 3, 3))
        s.tap(2.5, 3, 3, crit=True)
        s.trace(2.5, 3, 3, crit=True)
        s.chain((3, 3, 3), (3.5, 3, 3))
        s.add(3.5, 3, 3, base=11, category=8, direction=2)
        p = self.pjsk(s)
        c = finish(p, draft(p)[0])
        self.assertEqual([n.kind for n in c.notes], ['FLK', 'CHR', 'FLK'])
        self.assertEqual(list(tail_traces(p, c)), [(c.notes[0], False)])
        c.notes[0].width = 4   # folern: the half beyond the held hand
        self.assertEqual(list(tail_traces(p, c)), [])

    def test_hold_restrike_has_a_clear_sample_between_tip_and_press(self):
        for bpm, gap in ((90, 6), (128, 7), (224, 12)):
            s = Score(bpm=bpm)
            s.chain((1, 0, 3), (1.125, 3, 3), (1.25, 3, 3))
            s.notes[-1]['noteBaseType'] = 12
            s.chain((1.25, 3, 3), (1.5, 3, 3), flick=True)
            p = self.pjsk(s)
            e = Edit(draft(p)[0], source=p)
            self.assertEqual([t for _, _, t in hold_restrikes(p, e.c)], [480-gap])
            e.restrike(1.25, 5, hold=True)
            c = self.again(finish(p, e.c))
            a, b = c.longs
            self.assertEqual((a.last, b.tick, b.last, b.air), (480-gap, 480, 576, 'AIR'))
            self.assertEqual(a.points[-2][0], 432)
            self.assertGreaterEqual(c.seconds(b.tick)-c.seconds(a.last), 2/60)
            self.assertFalse(list(hold_restrikes(p, c)) or missing(p, c))

    def test_hold_restrike_cannot_remove_a_real_release_or_shorten_a_bend(self):
        s = Score(bpm=224)
        s.chain((1, 0, 3), (1.125, 3, 3), (1.25, 3, 3))
        s.chain((1.25, 3, 3), (1.5, 3, 3))
        p = self.pjsk(s)
        e = Edit(draft(p)[0], source=p)
        with self.assertRaises(ValueError): e.restrike(1.25, 5, hold=True)
        p.longs[0].end = False
        e.c.longs[0].points.insert(-1, (470, 4, 4, False))
        with self.assertRaises(ValueError): e.restrike(1.25, 5, hold=True)
        e.c.longs[0].points.pop(-2)
        e.line(1.25, 5, 1.75)
        with self.assertRaises(ValueError): e.restrike(1.25, 5, hold=True)

    def test_real_restrike_stays_on_the_beat(self):
        for start, gold in ((3, False), (0, True)):
            s = Score()
            s.chain((1, start, 3), (1.5, 3, 3))
            s.notes[-1]['noteBaseType'] = 12
            s.tap(1.5, 3, 3, crit=gold)
            p = self.pjsk(s)
            c = finish(p, draft(p)[0])
            clashes = lambda: [t for t, text in check(c) if 'on the end of a long note' in text]
            self.assertEqual(clashes(), [576])
            Edit(c).restrike(1.5, 4)
            self.assertEqual(clashes(), [])
            self.assertEqual(c.longs[0].last, 570)
            self.assertEqual([(n.tick, n.kind) for n in c.notes], [(576, 'CHR' if gold else 'TAP')])
            self.assertEqual(missing(p, c), [])

    def test_restrike_cannot_shorten_past_the_last_bend(self):
        s = Score()
        s.chain((1, 0, 3), (1.5 - 4/384, 2, 3), (1.5, 3, 3))
        s.tap(1.5, 3, 3)
        c, _ = draft(self.pjsk(s))
        with self.assertRaises(ValueError): Edit(c).restrike(1.5, 4)
        self.assertEqual(c.longs[0].last, 576)

    def test_keys_side_by_side_stay_so(self):
        for lanes in ((5, 7), (0, 2, 4, 6, 8, 10), (1, 3, 5, 7), (4, 6, 4, 6, 8)):
            s = Score()
            for i, lane in enumerate(lanes): s.tap(1 + i / 24, lane)
            notes = draft(self.pjsk(s))[0].notes
            for a, b in zip(notes, notes[1:]): self.assertLessEqual(min(a.cell + a.width, b.cell + b.width), max(a.cell, b.cell), lanes)
        p, c = self.pjsk(s), draft(self.pjsk(s))[0]
        self.assertEqual(forgiven(p, c), [])
        c.notes[0].width += 1
        self.assertEqual(len(forgiven(p, c)), 1)

    def test_a_relay_does_not_claim_the_tap_beside_it(self):
        s = Score(bpm=180)
        s.chain((1, 0, 3), (1.1875, 4, 3))
        s.tap(1.1875, 7, 3)
        s.chain((1.25, 4, 3), (1.5, 0, 3))
        s.tap(1.25, 7, 3)
        p = self.pjsk(s)
        c = self.again(finish(p, draft(p)[0]))
        self.assertEqual(len(c.longs), 1)
        self.assertEqual(len(c.notes), 2)
        self.assertEqual(forgiven(p, c), [])
        # A genuinely overlapping attack must still be reported.
        c.notes.append(Note('TAP', 480, 5, 5))
        self.assertEqual(len(forgiven(p, c)), 1)

    def test_a_real_tap_can_be_hidden_by_a_step_but_a_trace_belongs_there(self):
        s = Score()
        s.tap(1.25, 0, 5, crit=True)
        s.tap(1.25, 5, 3)
        s.trace(1.5, 0, 5, crit=True)
        p = self.pjsk(s)
        c, _ = draft(p)
        c.notes = [n for n in c.notes if n.tick == 480 and n.cell == 7]
        e = Edit(c)
        e.slide((1, 4, 3), (1.25, 3, 4), (1.5, 0, 7), (1.75, 4, 3))
        self.assertEqual(missing(p, c), [])
        self.assertEqual(list(relay_taps(p, self.again(c))), [(480, 0, 7)])
        e.add('CHR', 1.25, 0, 3)
        self.assertEqual(list(relay_taps(p, self.again(c))), [])

    def test_a_tap_a_slide_is_swept_into_is_an_extap(self):
        s = Score(); s.chain((1, 0, 3), (1.25, 8, 3)); s.tap(1.25, 8, 3); s.tap(1.25, 0)
        c, _ = draft(self.pjsk(s)); guard(c)
        self.assertEqual({n.cell: n.kind for n in c.notes}[0], 'TAP')
        self.assertEqual({n.cell: n.kind for n in c.notes if n.cell}.popitem()[1], 'CHR')

    def test_last_sensor_of_a_slide_protects_mirrored_restrikes(self):
        s = Score(bpm=120)
        s.chain((1, 0, 3), (1.25, 3, 3))
        s.chain((1, 9, 3), (1.25, 6, 3))
        m = 1.25 + 14/RES
        s.tap(m, 3, 3)
        s.chain((m, 6, 3), (1.75, 9, 3))
        s.tap(m, 0, 3)
        e = Edit(draft(self.pjsk(s))[0])
        e.line(m, 4, 1.5, ex=False)
        self.assertEqual(sorted((n.kind, cell) for n, cell, _ in slide_pickups(e.c)),
                         [('SLD', 9), ('TAP', 6)])
        self.assertEqual(sum('SLIDE enters key' in what for _, what in check(e.c)), 2)
        self.assertEqual(guard(e.c), 2)
        self.assertEqual(guard(e.c), 0)
        c = self.again(e.c)
        self.assertEqual([(n.cell, n.kind) for n in c.notes], [(0, 'TAP'), (4, 'CHR')])
        self.assertTrue(c.longs[-1].ex)
        self.assertEqual(c.lines[0].target, 'CHR')
        self.assertFalse(any('SLIDE enters key' in text or 'no matching' in text for _, text in check(c)))

    def test_slow_sensor_crossing_and_an_unrelated_hold(self):
        s = Score(bpm=120)
        s.chain((1, 0, 6), (3, 0, 12))
        s.chain((4, 3, 3), (5, 3, 3))
        s.tap(1.5 + 14/RES, 3, 3)
        s.tap(4.5, 3, 3)
        c = draft(self.pjsk(s))[0]
        self.assertEqual([(n.tick, x) for n, x, _ in slide_pickups(c)], [(590, 5)])
        guard(c)
        self.assertEqual([n.kind for n in c.notes], ['CHR', 'TAP'])

    def test_a_stationary_tip_and_a_clear_gap_keep_plain_taps(self):
        s = Score(bpm=120)
        for m in (1, 2):
            s.chain((m, 0, 3), (m+.25, 3, 3))
            s.tap(m+.25 + (5 if m == 1 else 20)/RES, 3, 3)
        s.chain((3, 3, 3), (3.25, 3, 3))
        s.tap(3.25 + 14/RES, 3, 3)
        c = draft(self.pjsk(s))[0]
        self.assertFalse(list(slide_pickups(c)))
        guard(c)
        self.assertEqual([n.kind for n in c.notes], ['TAP']*3)

    def test_a_sensor_crossed_just_after_a_sample_is_read_one_frame_later(self):
        s = Score(bpm=120)
        s.chain((1, 0, 3), (1.25, 3, 3), (1.25 + 8/RES, 3, 3))
        s.chain((2, 0, 3), (2.25, 3, 3))
        for m in (1.25, 2.25): s.tap(m + 18/RES, 3, 3)   # 93.75 ms after crossing
        c = draft(self.pjsk(s))[0]
        (n, cell, gap), = slide_pickups(c)
        self.assertEqual((cell, gap), (6, .09375))
        guard(c)
        self.assertEqual([v.kind for v in c.notes], ['CHR', 'TAP'])

    def test_lane_edges_are_fixed_keys(self):
        # Each lane edge at the nearest key edge, mirrored: every 3 lanes are 4 keys
        s = Score()
        for lane in range(0, 12, 2): s.tap(1 + lane / 12, lane, 2)
        notes = draft(self.pjsk(s))[0].notes
        self.assertEqual([(n.cell, n.cell + n.width) for n in notes], [(0, 3), (3, 5), (5, 8), (8, 11), (11, 13), (13, 16)])
        # In the middle it stays there, mirrored pairs stay mirrored
        for lanes, keys in ((2, (7, 2)), (4, (5, 6)), (6, (4, 8)), (8, (3, 10)), (10, (1, 14))):
            s = Score(); s.tap(1, 6 - lanes // 2, lanes)
            n, = draft(self.pjsk(s))[0].notes
            self.assertEqual((n.cell, n.width), keys, lanes)
        s = Score(); s.tap(1, 1, 3); s.tap(1, 8, 3)
        self.assertEqual(sorted((n.cell, n.width) for n in draft(self.pjsk(s))[0].notes), [(1, 4), (11, 4)])

    def test_traces_on_the_keys_just_struck_are_held(self):
        # A tap, then traces in the same place every 1/24: PJSK passes them with the finger down. One HOLD
        s = Score(); s.tap(1, 3, 3, crit=True)
        for i in range(1, 6): s.trace(1 + i / 24, 3, 3, crit=True)
        s.tap(2, 8)
        c, _ = draft(self.pjsk(s))
        self.assertEqual([(l.kind, l.points[0][0], l.points[-1][0]) for l in c.longs], [('HLD', RES, RES + round(5 * RES / 24))])
        self.assertEqual([n.tick for n in c.notes], [2 * RES])
        # Moved on, or long after: keys of their own
        s = Score(); s.tap(1, 3, 3); s.trace(1.25, 3, 3); s.trace(1.5, 6, 3); s.tap(2, 8)
        self.assertEqual(draft(self.pjsk(s))[0].longs, [])
        # Rubbed to and fro between two places that overlap: no HOLD
        s = Score()
        for i in range(8): s.trace(1 + i / 48, 2 if i % 2 else 0, 4)
        s.tap(2, 8)
        self.assertEqual(draft(self.pjsk(s))[0].longs, [])

    def test_repeated_traces_start_separate_yellow_holds(self):
        s = Score()
        for m, critical in ((1, False), (1.25, True)):
            s.trace(m, 3, 3, crit=critical)
            s.trace(m + 1 / 32, 3, 3, crit=critical)
        s.tap(1.5, 3, 3)
        s.trace(1.5 + 1 / 32, 3, 3)
        s.tap(2, 8)
        c = self.again(draft(self.pjsk(s))[0])
        self.assertEqual([(l.kind, l.tick, l.last, l.ex) for l in c.longs],
                         [('HLD', t, t + 12, ex) for t, ex in ((384, True), (480, True), (576, False))])

    def test_a_slide_that_widens_on_one_side_sweeps_those_keys(self):
        # チルドレンレコード 10: the left edge stays, the right sweeps over a TAP's keys just before it
        c = Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)])
        c.longs = [Long('SLD', [(RES, 0, 3, True), (RES + RES // 16, 0, 8, False), (2 * RES, 0, 8, True)])]
        c.notes = [Note('TAP', RES + RES // 16 + 6, 5, 2)]
        guard(c)
        self.assertEqual(c.notes[0].kind, 'CHR')

    def test_air_does_not_end_rushing_into_the_face(self):
        # folern 64: an AIR line off a CHR ends in the air as the scroll speeds up to 5x
        c = Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)], sfl=[(int(1.6 * RES), int(.4 * RES), 5.0)])
        c.notes = [Note('CHR', int(1.5 * RES), 4, 4)]
        c.lines = [Line('CHR', [(int(1.5 * RES), 4, 4, 5.0, False), (2 * RES, 4, 4, 5.0, False)])]
        c.crushes = [Crush(RES, 0, 8, 2.0, RES, 0, 2, 7.0, 1, 'NON')]
        guard(c)
        self.assertEqual((c.lines, c.notes[0].air), ([], 'AIR'))   # too short before the speed-up: an AIR
        cuts = [t for z in c.crushes for t, *_ in z.plates()]
        self.assertEqual((min(cuts), max(cuts)), (RES, int(1.6 * RES)))
        self.assertNotIn(int(1.5 * RES), cuts)  # leave the lift's key clear too
        self.assertEqual(check(c), [])

    def test_a_guide_from_a_tap_to_a_trace_is_a_slide(self):
        # CHAOS 34: a plain TAP, a guide off it, a plain trace where it ends: the hand slides there
        s = Score(); s.tap(1, 4, 4); s.chain((1, 4, 4), (1.125, 8, 4), guide=True); s.trace(1.125, 8, 4); s.tap(2, 0)
        c, _ = draft(self.pjsk(s))
        slide, = c.longs
        self.assertEqual((slide.kind, slide.tick, slide.last, slide.points[-1][1:3]), ('SLD', RES, RES + RES // 8, (11, 5)))
        self.assertEqual([n.tick for n in c.notes], [2 * RES])

    def test_a_guide_ends_on_the_nearer_of_two_traces(self):
        # 0638 3.25: a trace where the guide stops, and the one at its end 4 ticks
        # later. The slide goes to its end, and no point comes after its last.
        s = Score(108); s.tap(1, 9, 3)
        s.chain((1, 9, 3), (1 + 1/48, 6, 3), (1.125, 6, 3), (1.125 + 1/96, 8, 3), guide=True)
        s.trace(1.125, 6, 3); s.trace(1.125 + 1/96, 8, 3)
        c, _ = draft(self.pjsk(s))
        slides = [l for l in c.longs if l.kind == 'SLD']
        self.assertEqual(len(slides), 1)
        ticks = [p[0] for p in slides[0].points]
        self.assertEqual(ticks, sorted(set(ticks)))
        self.assertEqual(ticks[-1], 384 + 52)

    def test_a_curved_guide_stops_at_a_trace_just_before_its_end(self):
        # 0765 23.94: the trace is 4 ticks before the end of a curved guide.
        # None of the points of the curve may come after it.
        s = Score(130); s.tap(1, 6, 4)
        s.chain((1, 6, 4, 1), (1 + 1/32, 3, 5, 2), (1.0625, 7, 5), guide=True); s.trace(1.0625 - 1/96, 5, 5)
        c, _ = draft(self.pjsk(s))
        slide, = c.longs
        ticks = [p[0] for p in slide.points]
        self.assertEqual(ticks, sorted(set(ticks)))
        self.assertEqual(ticks[-1], 384 + 20)

    def test_flicks_that_jitter_on_their_way_are_a_slide(self):
        # CHAOS 54.5: traces 1/64 apart that jump to and fro but go right to left on the whole
        s = Score(bpm=150)
        for i, lane in enumerate((8, 11, 7, 10, 6, 9, 5, 8, 4, 7, 3, 6, 2, 5, 1, 4)): s.trace(1 + i / 64, lane, 3)
        s.tap(2, 0)
        c, _ = draft(self.pjsk(s))
        self.assertEqual([l.kind for l in c.longs], ['SLD'])
        self.assertEqual([n.kind for n in c.notes], ['TAP'])

    def test_a_flicked_tap_that_traces_spread_from_is_one_fling(self):
        # スーサイドパレヱド 72.625: a critical TAP flicked right, four critical traces flicked right 1/128 on
        s = Score()
        s.flick(1, 0, 3, direction=2, crit=True)
        for i, lane in enumerate((1, 2, 3, 4)): s.add(1 + (i + 1) / 128, lane, 3, base=4, category=8, direction=2, crit=True)
        s.tap(2, 8)
        c, _ = draft(self.pjsk(s))
        slide, = c.longs
        self.assertEqual((slide.kind, slide.tick, bool(slide.air)), ('SLD', RES, True))   # from the TAP, up off its end
        self.assertEqual([n.tick for n in c.notes], [2 * RES])

    def test_a_trace_on_a_long_note_that_leaps(self):
        # A slide that jumps from edge to edge every few ticks: a trace where it was a moment ago is on it
        s = Score(); s.chain((1, 0, 4), *((1 + i / 96, 0 if i % 2 else 8, 4) for i in range(1, 24)), (1.25, 0, 4))
        s.trace(1 + 1 / 96 + 1 / 384, 8, 4, crit=True); s.tap(2, 8)
        c, _ = draft(self.pjsk(s))
        self.assertEqual([n.tick for n in c.notes], [2 * RES])

    def test_a_long_note_shaken_many_times_a_tick(self):
        s = Score(); s.chain((1, 2, 4), *((1.5 + i / 2000, 2 + i % 2 * 4, 4) for i in range(900)), (2, 4, 2))
        l, = draft(self.pjsk(s))[0].longs
        ticks = [q[0] for q in l.points]
        self.assertEqual(ticks, sorted(set(ticks))); self.assertEqual((ticks[0], ticks[-1]), (RES, 2 * RES))

    def test_speed(self):
        c, _ = draft(self.pjsk(Score(speeds=((1, 0.5), (2, 1)))))
        self.assertEqual(c.sfl, [(RES, RES, 0.5)])
        s = Score(speeds=((1, 0.5),)); s.tap(3, 4)
        c, _ = draft(self.pjsk(s))
        self.assertEqual(c.sfl, [(RES, 4 * RES, 0.5)])


class Edits(Charts):
    def test_follow_fast_guides_through_a_pause_to_a_lifting_hold(self):
        s, e = Score(), Edit(Chart())
        s.tap(1, 0, 3, crit=True)
        e.add('CHR', 1, 0, 4)
        for m, x, y in ((1, 0, 6), (1.125, 6, 0)):
            s.chain((m, x, 3), (m+8/RES, y, 3), guide=True)
            s.trace(m+4/RES, 3, 3)
            s.chain((m+8/RES, y, 3), (m+.125, y, 3), flick=m > 1)
            s.notes[-2].update(noteBaseType=4, category=4)
            e.hold(m+8/RES, m+.125, y*4//3, 4, ex=True, air='AIR' if m > 1 else '')
        e.line(1.25, 0, 1.5)
        p = e.source = self.pjsk(s)
        self.assertEqual(list(guide_entries(p, e.c)), [((384, 0, 4), (392, 8, 4)), ((432, 8, 4), (440, 0, 4))])
        e.lead_in(1, 0, 8, 8)
        e.lead_in(1.125, 8, 8, 0, tail=True)
        c = self.again(finish(p, e.c))
        arm, = c.longs
        self.assertTrue(arm.ex)
        self.assertEqual([(t, x) for t, x, w, show in arm.points if show],
                         [(384, 0), (388, 4), (392, 8), (432, 8), (436, 4), (440, 0), (480, 0)])
        self.assertEqual(c.lines[0].target, 'SLD')
        self.assertFalse(c.notes or list(guide_entries(p, c)) or check(c))

    def test_moving_into_a_hold_keeps_an_independent_adjacent_head(self):
        s = Score()
        s.tap(1, 9, 3)
        s.chain((1+6/RES, 6, 3), (1.25, 6, 3))
        s.notes[-2].update(noteBaseType=4, category=4)
        s.chain((1.25, 3, 4), (1.75, 0, 3))
        p = self.pjsk(s)
        e = Edit(draft(p)[0], source=p)
        e.lead_in(1, 12, 6, 8)
        c = self.again(finish(p, e.c))
        self.assertEqual([l.points[0][:3] for l in c.longs], [(384, 12, 4), (480, 4, 5)])
        self.assertEqual(c.longs[0].last, 480)
        self.assertFalse(c.longs[0].ex)

    def test_a_tap_sweeps_onto_a_trace_that_opens_a_headless_strip(self):
        s, e = Score(), Edit(Chart())
        s.tap(1, 4, 4)
        s.chain((1, 4, 4), (1+8/RES, 0, 3), guide=True)
        s.trace(1+4/RES, 2, 3)
        s.trace(1+8/RES, 0, 3)
        s.chain((1+8/RES, 0, 3), (1.25, 0, 3))
        s.notes[-2].update(noteBaseType=9)
        p = e.source = self.pjsk(s)
        self.assertFalse(next(l for l in p.longs if l.kind != 'GUIDE').head)
        e.add('TAP', 1, 5, 6)
        e.hold(1+8/RES, 1.25, 0, 4, ex=True)
        e.lead_in(1, 5, 8, 0)
        l, = e.c.longs
        self.assertEqual([(t, x, w) for t, x, w, show in l.points if show],
                         [(384, 5, 6), (388, 3, 4), (392, 0, 4), (480, 0, 4)])
        self.assertFalse(l.ex or e.c.notes)

    def test_named_sweeps_keep_both_hands_and_reject_a_lift_or_a_real_head(self):
        s, e = Score(), Edit(Chart())
        for start, middle, end in ((0, 2, 3), (9, 7, 6)):
            s.tap(1, start, 3)
            s.trace(1+3/RES, middle, 3)
            s.chain((1+6/RES, end, 3), (1.25, end, 3), flick=True)
            s.notes[-2].update(noteBaseType=4, category=4)
            e.add('TAP', 1, start*4//3, 4)
            e.hold(1+6/RES, 1.25, end*4//3, 4, ex=True, air='AIR')
        s.tap(2, 0, 3)
        s.chain((2+6/RES, 3, 3), (2.25, 3, 3))
        e.add('TAP', 2, 0, 4)
        e.hold(2+6/RES, 2.25, 4, 4)
        e.source = self.pjsk(s)
        with self.assertRaises(ValueError): e.lead_in(2, 0, 6, 4)
        with self.assertRaises(ValueError): e.lead_in(1, 0, 6, 4)
        e.air(1, 0)
        with self.assertRaises(ValueError): e.lead_in(1, 0, 6, 4, side='L')
        e.air(1, 0, '')
        e.lead_in(1, 0, 6, 4, side='L')
        e.lead_in(1, 12, 6, 8, side='R')
        c = self.again(finish(e.source, e.c))
        self.assertEqual([l.points[1][:2] for l in c.longs if l.air], [(387, 3), (387, 9)])
        self.assertEqual([n.tick for n in c.notes], [768])

    def test_a_wide_pickup_keeps_each_unjudged_arm_and_the_other_tap(self):
        s, e = Score(), Edit(Chart())
        s.tap(1, 3, 6, crit=True)
        s.tap(1, 9, 3)
        e.add('CHR', 1, 4, 8)
        e.add('TAP', 1, 12, 4)
        for lane in (0, 9):
            s.chain((1, 3, 3), (1.25, lane, 3), flick=True)
            s.notes[-2].update(noteBaseType=9)
            e.slide((1, 4, 4), (1.25, 4*lane//3, 4), air='AIR')
        e.source = self.pjsk(s)
        before = [l.at(386) for l in e.c.longs]
        e.taper(1, 5)
        c = self.again(finish(e.source, e.c))
        self.assertEqual([(n.tick, n.cell) for n in c.notes], [(384, 12)])
        self.assertEqual([l.points[-1] for l in c.longs], [(480, 0, 4, True), (480, 12, 4, True)])
        for l, (x, w) in zip(c.longs, before):
            self.assertTrue(l.ex)
            self.assertEqual(l.air, 'AIR')
            self.assertEqual(l.points[0], (384, 4, 8, True))
            self.assertEqual(l.points[1][::3], (386, False))
            self.assertAlmostEqual(l.at(386)[0], x, places=3)
            self.assertAlmostEqual(l.at(386)[1], w, places=3)

    def test_taper_rejects_another_head_an_offset_tap_and_a_lift(self):
        s, e = Score(), Edit(Chart())
        for m in (1, 2, 3, 4, 5):
            s.tap(m, 3, 6)
            s.chain((m, 3, 3), (m+.5, 9, 3))
            if m != 1: s.notes[-2].update(noteBaseType=9)
            e.add('TAP', m, 5 if m == 2 else 4, 8, air='AIR' if m == 3 else '')
            e.slide((m, 4, 4), (m+.5, 12, 4))
        e.line(4, 5, 4.25)
        e.slide((5, 8, 4), (5.5, 0, 4))
        e.source = self.pjsk(s)
        for m in (1, 2, 3, 4, 5):
            with self.assertRaises(ValueError): e.taper(m, 5)
        self.assertEqual(len(e.c.notes), 5)

    def test_pair_lands_on_one_tap(self):
        s = Score()
        for m in (1, 2):
            s.flick(m, 0, 3)
            s.flick(m, 9, 3)
        s.tap(1.25, 3, 6)
        s.tap(2.25, 0, 12)
        e = Edit(draft(self.pjsk(s))[0])
        with self.assertRaises(ValueError): e.land_pair(1, 0, 1, 1.25, 8)
        for m in (1, 2): e.land_pair(m, 0, 12, m+.25, 8)
        c = self.again(finish(None, e.c))
        self.assertEqual([n.kind for n in c.notes], ['CHR'] * 6)
        self.assertEqual([l.points[-1][1:3] for l in c.lines], [(4, 4), (8, 4), (0, 4), (12, 4)])
        self.assertFalse(check(c))

    def test_line_converts_both_taps_and_attaches_to_the_gold_pickup(self):
        s = Score()
        for m in (1, 2):
            s.flick(m, 0, 3)
            s.tap(m+.25, 6, 3)
        e = Edit(draft(self.pjsk(s))[0])
        e.line(1, 0, 1.25, 8)
        e.line(2, 0, 2.25, 8, ex=False)
        c = self.again(finish(None, e.c))
        self.assertEqual([n.kind for n in c.notes], ['CHR', 'CHR', 'TAP', 'TAP'])
        self.assertEqual([l.target for l in c.lines], ['CHR', 'TAP'])
        self.assertFalse(check(c))

    def chart(self, score=None):
        return draft(self.pjsk(score or demo()))[0]

    def test_glide_keeps_visible_beats_and_a_sharp_corner(self):
        s = Score()
        s.tap(2, 8)
        e = Edit(self.chart(s))
        cells = (0, 1, 3, 5, 3, 1, 0)
        e.glide(4, *((1 + i/16, x) for i, x in enumerate(cells)), ex=True, air='AIR')
        l, = self.again(e.c).longs
        self.assertEqual([(t, x) for t, x, _, v in l.points if v],
                         [(RES + 24*i, x) for i, x in enumerate(cells)])
        self.assertGreater(len(l.points), len(cells))
        self.assertTrue(all(0 <= x <= 5 and w == 4 for _, x, w, _ in l.points))
        self.assertEqual(l.at(RES + 72 - 12), (4, 4))
        self.assertEqual(l.at(RES + 72 + 12), (4, 4))
        self.assertEqual((l.ex, l.air), (True, 'AIR'))

    def test_glide_crossing_does_not_splice_the_other_tail(self):
        s = Score()
        s.chain((1, 5, 2), (1.125, 4, 4))
        s.tap(2, 8)
        e = Edit(self.chart(s))
        e.glide(6, *((1 + i/24, x) for i, x in ((0, 1), (1, 2), (2, 3), (4, 7), (5, 8), (6, 9))))
        c = self.again(e.c.sort())
        self.assertEqual(sorted((l.points[0][1], l.last) for l in c.longs),
                         [(1, RES + 96), (7, RES + 48)])

    def test_trace_sweep_ending_just_before_a_hold(self):
        # snooze APPEND m41.875: the moving hand reaches a new
        # HOLD in 25 ms. It should be possible to flick straight in.
        s = Score(bpm=150)
        s.tap(1, 0, 3)
        for i in range(1, 5): s.trace(1 + i/64, i, 3)
        s.chain((1 + 5/64, 5, 3), (1.5, 5, 3))
        p = self.pjsk(s)
        c, _ = draft(p)
        slide, hold = c.longs
        self.assertEqual(sweep_landings(p, c), [slide.points[-1][:3]])
        hold.points[0] = (hold.tick + 12, *hold.points[0][1:])
        self.assertEqual(sweep_landings(p, c), [])
        hold.points[0] = (hold.tick - 12, *hold.points[0][1:])
        Edit(c).swipe(1, 0, 'R', head='TAP')
        self.assertEqual(sweep_landings(p, c), [])
        self.assertEqual(missing(p, c), [])

    def test_original_slide_is_not_a_trace_sweep(self):
        s = Score(bpm=150)
        s.chain((1, 0, 3), (1.0625, 4, 3))
        s.trace(1.03125, 2, 3)
        s.trace(1.0625, 4, 3)
        s.chain((1 + 5/64, 5, 3), (1.5, 5, 3))
        p = self.pjsk(s)
        self.assertEqual(sweep_landings(p, draft(p)[0]), [])

    def test_two_slides_following_one_trace_row(self):
        # 0676 APPEND m92: the hand-drawn turn has fewer points than
        # the draft. A second branch that goes the other way is fine.
        s = Score()
        for i in range(9): s.trace(1 + i/32, 3 + min(i, 8-i), 3)
        p = self.pjsk(s)
        c = Chart()
        e = Edit(c)
        e.slide((1, 4, 4), (1.0625, 7, 4), (1.125, 9, 4), (1.1875, 7, 4), (1.25, 4, 4))
        e.slide((1, 4, 4), (1.0625, 2, 4), (1.125, 0, 4), (1.25, 4, 4))
        self.assertEqual(repeated_sweeps(p, c), [])
        e.slide((1, 4, 4), (1.09375, 8, 4), (1.125, 9, 4), (1.25, 4, 4))
        self.assertEqual(repeated_sweeps(p, c), [(384, 4, 4)])

    def test_wide_flicks_over_a_draft_slide(self):
        # 0668 APPEND m75 and 0676 APPEND m180: a tap starts
        # both a hand-written rub and a slide made from its traces.
        s = Score()
        s.tap(1, 0, 3, crit=True)
        for i in range(1, 9): s.trace(1 + i/32, i, 3)
        p = self.pjsk(s)
        e = Edit(Chart())
        e.slide((1, 0, 4), (1.125, 5, 4), (1.25, 11, 4))
        for i in range(1, 4): e.add('FLK', 1+i/16, 0 if i % 2 else 5, 11)
        self.assertEqual(scrub_slides(p, e.c), [(384, 0, 4)])
        # An original held path through the same gestures is independent.
        s.chain((1, 0, 3), (1.25, 8, 3))
        self.assertEqual(scrub_slides(self.pjsk(s), e.c), [])
        e.unhold(1, 0, 'CHR')
        self.assertEqual(scrub_slides(p, e.c), [])

    def test_flick_tap_review_uses_time_and_unprotected_keys(self):
        # folern MASTER m100: a separate attack on the departing hand's keys.
        s = Score(bpm=200)
        s.trace(1, 0, 3)
        s.tap(1.0625, 0, 3)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms))
        e.add('FLK', 1, 0, 4, flick='L')
        e.add('TAP', 1.0625, 0, 4)
        e.add('TAP', 1.0625, 4, 4)  # a lone FLK beside the other hand
        e.add('TAP', 1.125, 0, 4)   # too late for this stroke
        self.assertEqual(list(flick_taps(p, e.c)), [(e.c.notes[0], e.c.notes[1])])
        e.kind(1.0625, 1, 'CHR')
        self.assertFalse(list(flick_taps(p, self.again(e.c))))

    def test_short_guided_rub_beside_a_tap(self):
        # メモリア MASTER m60: the other hand is only one key away.
        # A quick pass through the same keys needs no extra rub.
        for step, guided, flag in ((1/16, True, True), (1/32, True, False), (1/16, False, False)):
            with self.subTest(step=step, guided=guided):
                s = Score(bpm=205)
                s.tap(1, 4, 3)
                if guided: s.chain((1, 4, 3), (1 + 2*step, 1, 3), guide=True)
                s.trace(1 + step, 3, 3)
                s.trace(1 + 2*step, 1, 3)
                s.tap(1 + 2*step, 7, 3)
                p = self.pjsk(s)
                e = Edit(Chart(bpms=p.bpms))
                e.add('FLK', 1 + step, 4, 4, flick='L')
                e.add('FLK', 1 + 2*step, 1, 4, flick='L')
                e.add('TAP', 1 + 2*step, 9, 4)
                hits = [(f.cell, t.cell) for f, t in flick_taps(p, self.again(e.c))]
                self.assertEqual(hits, [(4, 9)] if flag else [])

    def test_long_trace_rub_is_a_review_hint(self):
        # 0503 APPEND m48-55: each step is too slow to be grouped
        # with a fast swipe, but the hand stays down for many bars.
        s = Score(bpm=210)
        for i in range(32):
            if i == 16: s.tap(1 + i/16, 0, 3, crit=True)
            else: s.trace(1 + i/16, 3 + min(i % 8, 8 - i % 8), 3)
        p = self.pjsk(s)
        c, _ = draft(p)
        self.assertEqual(long_trace_rubs(p, c), [(384, 1128, 31)])
        e = Edit(c)
        e.clear(1, 3, ('FLK',))
        e.glide(4, (1, 4), (1.5, 9), (2, 4), (2.5, 9), (2.9375, 5))
        self.assertEqual(long_trace_rubs(p, c), [])

    def test_short_passes_and_real_flicks_do_not_make_a_long_rub(self):
        s = Score(bpm=150)
        for m in (1, 2, 3):
            for i in range(6): s.trace(m + i/16, i, 3)
        for i in range(20): s.add(4 + i/16, 5, 3, base=11, category=8)
        p = self.pjsk(s)
        self.assertEqual(long_trace_rubs(p, draft(p)[0]), [])

    def test_swipe_off_a_hold(self):
        # Four traces start at a release. The new keys of the first
        # are alongside the HOLD, the other hand stays on its own.
        s = Score(bpm=200)
        s.chain((.75, 0, 3), (1, 0, 3))
        s.notes[1]['noteBaseType'] = 12
        s.chain((.75, 11, 1), (1.5, 11, 1))
        s.trace(1, 0, 5)
        for i in range(3): s.trace(1 + (i+1)/24, 5 + 2*i, 2)
        s.tap(2, 8)
        p, e = self.pjsk(s), Edit(self.chart(s), offset=2)
        self.assertEqual(sweep_restarts(p, e.c), [(RES, 0, 7)])
        sweep = e.long(3, 1)
        sweep.points.insert(1, (RES + 8, 3.5, 5, False))
        self.assertEqual(sweep_restarts(p, e.c), [(RES, 0, 7)])
        sweep.points.pop(1)
        e.swipe(3, 1, 'R')
        e.place(3, 5, 4, 3)
        c = self.again(e.c.sort())
        self.assertEqual([l.kind for l in c.longs], ['HLD', 'HLD'])
        self.assertEqual([(n.tick, n.flick) for n in c.notes if n.kind == 'FLK'],
                         [(RES + 16*i, 'R') for i in range(4)])
        self.assertEqual(c.notes[0].cell, 4)
        self.assertEqual((sweep_restarts(p, c), missing(p, c)), ([], []))

    def test_tap_then_swipe_out_and_back(self):
        s = Score(bpm=200)
        s.chain((.75, 0, 3), (1, 0, 3))
        s.tap(1, 0, 3, crit=True)
        for i, lane in enumerate((2, 4, 6, 4, 2, 0), 1): s.trace(1 + i/24, lane, 3)
        s.tap(2, 8)
        e = Edit(self.chart(s))
        self.assertEqual(sweep_restarts(self.pjsk(s), e.c), [])  # real re-attack
        e.long(1, 1).air = 'AUL'
        with self.assertRaises(ValueError): e.swipe(1, 1, 'RL', head='CHR')
        e.swipe(1, 1, 'RRRLLL', head='CHR')
        c = self.again(e.c.sort())
        self.assertEqual(c.notes[0].kind, 'CHR')
        self.assertEqual(''.join(n.flick for n in c.notes), 'RRRLLL')
        self.assertEqual([(n.tick, n.air) for n in c.notes if n.air], [(RES + 96, 'AUL')])

    def test_bounce(self):
        e = Edit(self.chart()); self.assertEqual(e.bounce(4.75, 1, 5.5), 6)
        self.assertEqual([z.tick for z in e.c.crushes if z.interval], [round((4.75 + i / 8) * RES) for i in range(1, 7)])
        self.assertEqual(made_up(self.pjsk(demo()), self.again(e.c)), [])

    def test_a_note_that_is_not_there(self):
        with self.assertRaises(LookupError): Edit(self.chart()).kind(0.1, 3, 'CHR')

    def test_off_the_keys(self):
        for wrong in (Note('TAP', 0, 14, 4), Long('HLD', [(0, 0, 4, True), (0, 0, 4, True)])):
            c = self.chart(); (c.notes if isinstance(wrong, Note) else c.longs).append(wrong)
            with self.assertRaises(ValueError): self.again(c)

    def test_ground_lays_a_line_no_flick_started_back_on_the_floor(self):
        def edited(start):
            s = Score(bpm=120)
            getattr(s, start)(1, 1, 3)
            s.chain((1, 1, 3), (1.25, 4, 3), (1.5, 1, 3), guide=True)
            for m, lane in ((1.125, 2.5), (1.25, 4), (1.375, 2.5), (1.5, 1)): s.trace(m, round(lane), 3)
            s.tap(3, 8)
            p = self.pjsk(s)
            c = draft(p)[0]
            return Edit(c, 0, p), len(c.lines)
        e, lines = edited('tap')
        self.assertEqual(lines, 1)
        self.assertEqual(e.ground(), [1])
        self.assertFalse(e.c.lines)
        l, = self.again(e.c).longs
        self.assertEqual([t for t, _, _, shown in l.points if shown], [384, 432, 480, 528, 576])
        self.assertFalse(l.ex)                      # the tap it starts from was red
        self.assertEqual(l.at(480), (5, 4))
        self.assertFalse(missing(e.source, e.c))
        self.assertEqual([n.tick for n in e.c.notes], [3 * RES])
        self.assertEqual(e.ground(), [])            # nothing left to do
        e, lines = edited('flick')                  # a flick does lift the hand
        self.assertEqual((e.ground(), len(e.c.lines)), ([], lines))

    def test_ground_keeps_a_key_of_its_own_at_the_far_end(self):
        s = Score(bpm=120)
        s.trace(1, 1, 3)
        s.chain((1, 1, 3), (1.5, 1, 3), guide=True)
        s.trace(1.25, 1, 3); s.tap(1.5, 1, 3); s.tap(3, 8)
        p = self.pjsk(s)
        e = Edit(draft(p)[0], 0, p)
        e.c.lines, e.c.longs = [], []
        e.c.notes = [Note('CHR', 384, 1, 4), Note('CHR', 480, 1, 4), Note('CHR', 576, 1, 4), Note('TAP', 3 * RES, 11, 2)]
        e.line(1, 2, 1.5, 2)
        self.assertEqual(e.ground(), [1])
        l, = e.c.longs
        self.assertEqual((l.kind, l.tick, l.last, l.ex), ('HLD', 384, 480, True))
        self.assertEqual([n.tick for n in e.c.notes], [576, 3 * RES])

    def test_carry_goes_on_through_traces_into_the_next_long_note(self):
        s = Score(bpm=120)
        s.tap(1, 5, 3); s.trace(1.0625, 8, 3)
        s.chain((1.125, 5, 3), (1.5, 5, 3)); s.notes[-2].update(category=6, noteBaseType=8)
        s.tap(1.0625, 2, 2); s.tap(3, 8)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms), 0, p)
        e.add('TAP', 1, 7, 4); e.add('FLK', 1.0625, 11, 4); e.add('TAP', 1.0625, 3, 2); e.hold(1.125, 1.5, 7, 4, air='AIR')
        e.carry(1, 8, (1.0625, 11), (1.125, 7))
        l, = self.again(e.c).longs
        self.assertEqual([p[:3] for p in l.points], [(384, 7, 4), (408, 11, 4), (432, 7, 4), (576, 7, 4)])
        self.assertEqual((l.ex, l.air), (False, 'AIR'))
        self.assertEqual([(n.tick, n.cell) for n in e.c.notes], [(408, 3)])     # the other hand's tap stays
        e.carry(1.5, 8, (1.75, 3, 3), air='')
        self.assertEqual((e.c.longs[0].points[-1], e.c.longs[0].air), ((672, 3, 3, True), ''))
        with self.assertRaises(ValueError): e.carry(1.75, 4, (1.75, 5))
        with self.assertRaises(LookupError): e.carry(2.5, 4, (2.75, 5))

    def test_follow_goes_along_the_guide_and_lifts_off_its_last_trace(self):
        s = Score(bpm=120)
        s.chain((1, 4, 3), (1.5, 4, 3)); s.chain((1.5, 4, 3), (2, 0, 3), guide=True)
        for i in range(1, 4): s.trace(1.5 + i / 8, 4 - i, 3)
        s.trace(2, 0, 3, direction=1); s.notes[-1].update(category=5, noteBaseType=5)
        s.tap(1.75, 9, 2); s.tap(3, 8)
        p = self.pjsk(s)
        p.notes = [n for n in p.notes if n.tick != 768] + [Note('TAP', 768, 0, 4, trace=True, flick='L')]
        e = Edit(Chart(bpms=p.bpms), 0, p)
        e.hold(1, 1.5, 5, 4); e.add('FLK', 1.75, 3, 4); e.add('TAP', 1.75, 12, 3)
        e.follow(1.5, 6)
        l, = self.again(e.c).longs
        self.assertEqual([(t, x) for t, x, _, shown in l.points if shown], [(384, 5), (576, 5), (624, 4), (672, 3), (720, 1), (768, 0)])
        self.assertEqual(l.air, 'AUL')
        self.assertEqual([(n.kind, n.cell) for n in e.c.notes], [('TAP', 12)])
        with self.assertRaises(LookupError): e.follow(1.75, 12)

    def test_outline_draws_both_edges_of_a_guide(self):
        s = Score(bpm=120)
        s.tap(1, 0, 12); s.chain((1, 0, 12), (2, 5, 2), guide=True); s.tap(3, 8)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms), 0, p)
        e.outline(1.5, 8)
        self.assertEqual([(c.tick, round(c.cell + c.width / 2, 1), c.tick + c.duration, round(c.cell2 + c.width2 / 2, 1)) for c in e.c.crushes],
                         [(384, 0.5, 768, 6.7), (384, 15.5, 768, 9.3)])
        with self.assertRaises(LookupError): e.outline(1.99, 1)

    def test_flow_turns_flicks_the_way_their_guide_moves(self):
        s = Score(bpm=120)
        s.tap(1, 0, 2); s.chain((1, 0, 2), (1.5, 4, 2), guide=True)
        for i in range(1, 5): s.trace(1 + i / 8, i, 2)
        s.trace(2, 0, 2); s.tap(3, 8)
        p = self.pjsk(s)
        e = Edit(Chart(bpms=p.bpms), 0, p)
        for i in range(1, 5): e.add('FLK', 1 + i / 8, i + 1, 2, flick='L')
        e.add('FLK', 2, 0, 3, flick='L')            # on no guide: left alone
        self.assertEqual(e.flow(), 4)
        self.assertEqual([n.flick for n in e.c.notes], ['R'] * 4 + ['L'])
        self.assertEqual(e.flow(), 0)

    def test_flow_makes_a_gold_trace_off_a_key_a_swipe(self):
        for lane, way in ((5, 'R'), (1, 'L')):
            s = Score(bpm=120)
            s.tap(1, 3, 2); s.chain((1, 3, 2), (1 + 1/48, lane, 2), guide=True)
            s.trace(1 + 1/48, lane, 2, crit=True); s.trace(2, 3, 2, crit=True); s.tap(3, 8)
            p = self.pjsk(s)
            e = Edit(Chart(bpms=p.bpms), 0, p)
            x = 7 if lane == 5 else 1
            e.add('CHR', 1 + 1/48, x, 3); e.add('CHR', 2, 4, 3)
            self.assertEqual(e.flow(), 1)
            self.assertEqual([(n.kind, n.flick) for n in e.c.notes], [('FLK', way), ('CHR', '')])


class Check(Charts):
    def test_mirrored_swipes_can_cancel_at_the_turn(self):
        s = Score(bpm=190)
        for m in (1, 2):
            step = 1/32 if m == 1 else 1/8
            for t in (m, m+2*step):
                s.trace(t, 2, 4)
                s.trace(t, 6, 4)
            s.trace(m+step, 3, 6)
        c = draft(self.pjsk(s))[0]
        self.assertEqual([t for t, msg in check(c) if 'mirrored pairs' in msg], [396])
        Edit(c).place(1 + 1/32, 5, 4, 7)
        self.assertFalse(any('mirrored pairs' in msg for _, msg in check(self.again(c))))

    def test_duplicate_path_includes_every_bend(self):
        s = Score()
        for mid in (3, 6, 3): s.chain((1, 0, 3), (1.25, mid, 3), (1.5, 9, 3))
        c = draft(self.pjsk(s))[0]
        self.assertEqual([t for t, msg in check(self.again(c)) if 'duplicate SLD path' in msg], [RES])

    def test_two_tails_together_cover_a_flick(self):
        s = Score()
        s.chain((1, 0, 6), (1.5, 0, 6))
        s.chain((1, 6, 6), (1.5, 6, 6))
        s.add(1.5, 3, 6, base=11, category=8)
        self.assertIn('FLK 4-12 on the end', self.found(s))
        s.notes[2]['laneStart'] += 1
        s.notes[3]['laneStart'] += 1
        self.assertNotIn('on the end', self.found(s))

    def test_air_action_interval_counts_from_last_action_not_last_bend(self):
        s = Score(bpm=150)
        s.flick(1, 0, 3)
        e = Edit(draft(self.pjsk(s))[0])
        e.line(1, 0, 1.375, via=[(1.25, 4, 4, 5, True), (1.3125, 3, 4, 5)])
        self.assertFalse(check(self.again(e.c)))  # 200 ms exactly
        e.line(1, 0, 1.375, via=[(1.3125, 4, 4, 5, True), (1.34375, 3, 4, 5)])
        self.assertEqual([t for t, msg in check(self.again(e.c)) if 'between actions' in msg], [504])

    def test_air_line_needs_the_actual_ground_key_or_release(self):
        # A red tap became gold, and a SLIDE release was accidentally
        # swallowed by a longer path. Both break the original attachments.
        s = Score()
        s.tap(1, 0, 3, crit=True)
        s.chain((2, 0, 3), (2.25, 3, 3), (2.5, 6, 3))
        c = draft(self.pjsk(s))[0]
        e = Edit(c)
        e.line(1, 1, 1.5, via=[(1.25, 0, 4, 5, True)])
        e.line(2.5, 8, 3)
        def errors():
            return [t for t, msg in check(self.again(c)) if 'AIR line has no matching' in msg]
        self.assertEqual(errors(), [])  # includes the AHD continuation
        c.lines[0].target = 'TAP'
        c.lines[1].points[0] = (864, 4, 4, 5, False)
        self.assertEqual(errors(), [384, 864])

    def found(self, score, *edits):
        c = draft(self.pjsk(score))[0]
        for edit in edits: edit(c)
        return ' / '.join(text for _, text in check(c))

    def beats(self, **more):
        s = Score(**more)
        for i in range(16): s.tap(i / 4, 8 if i % 2 else 2)
        return s

    def test_overlaid_stair_and_hold(self):
        s = Score()
        s.chain((1, 0, 3), (1.125, 6, 3), (1.5, 6, 3))
        s.chain((1.25, 6, 3), (1.375, 6, 3))
        s.tap(2, 8)
        def stair(c):
            for i in range(1, 4): c.notes.append(Note('TAP', RES + i * 12, 2 * i + 1, 2))
        self.assertIn('HOLD repeats', self.found(s))
        self.assertIn('stairs follow', self.found(s, stair))
        self.assertNotIn('stairs follow', self.found(s))

    def test_gesture_count_includes_short_charts(self):
        from stats import gestures
        s = Score()
        for m in (1, 2):
            s.flick(m, 0, 6)
            for i in range(1, 4): s.tap(m + i / 24, i, 2)
        path = self.dir / 'short.c2s'
        save_c2s(draft(self.pjsk(s))[0], path)
        self.assertEqual(sum(gestures(path).values()), 2)
        c = draft(self.pjsk(s))[0]
        c.longs.extend([Long('SLD', [(0, 0, 4, True), (96, x, 4, True)]) for x in (0, 4)])
        save_c2s(c, path)
        self.assertEqual(gestures(path)['same keys at the same tick: SLD+SLD'], 1)

    def test_lift_into_a_fast_roll(self):
        s = Score()
        s.flick(1, 0, 6)
        for i in range(1, 4): s.tap(1 + i / 24, i, 2)
        s.tap(2, 8)
        self.assertIn('three rapid taps', self.found(s))
        self.assertNotIn('three rapid taps', self.found(s, lambda c: setattr(c.notes[2], 'cell', 12)))

    def test_nothing_to_say(self): self.assertEqual(self.found(self.beats()), '')

    def test_plates(self):
        plate = lambda m: lambda c: c.crushes.append(Crush(round(m * RES), 4, 8, 5, 4, 4, 8, 1, 1, 'NON'))
        self.assertIn('cannot be seen', self.found(self.beats(), plate(2.1)))
        self.assertNotIn('scroll', self.found(self.beats(), plate(2.1)))
        self.assertIn('a plate where the scroll', self.found(self.beats(speeds=((2, 0), (2.5, 1))), plate(2.4)))

    def test_a_flick_on_the_end_of_a_hold(self):
        s = Score(); s.chain((1, 1, 3), (1.5, 1, 3))
        end = lambda c: c.notes.append(Note('FLK', round(1.5 * RES), *c.longs[0].points[-1][1:3], flick='L'))
        self.assertIn('on the end of a long note', self.found(s, end))

    def test_three_hands(self):
        s = Score(); s.flick(1, 5, 3); s.chain((1, 5, 3), (2, 5, 3), guide=True); s.tap(2, 5, 3)   # a hand is in the air
        s.tap(1.5, 0); s.tap(1.5, 10)
        self.assertIn('3 hands', self.found(s))

    def test_a_hand_that_holds_plays_on(self):
        s = Score(); s.chain((1, 0, 2), (2, 0, 2)); s.chain((1, 4, 2), (2, 4, 2))   # both the left hand's, its middle finger between
        for i in range(4): s.tap(1.125 + i / 4, 1, 4); s.tap(1.1875 + i / 4, 8, 4)
        self.assertNotIn('hands', self.found(s))
        for cells, many in (((2, 8), False), ((4, 6), True)):   # against what is held, and away from it
            s = Score(); s.chain((1, 0, 2), (2.5, 0, 2)); s.chain((1, 10, 2), (2.5, 10, 2))
            for i in range(12): s.tap(1.5 + i / 24, cells[i % 2], 2)
            self.assertNotIn('3 hands', self.found(s)); self.assertEqual(many, 'a run of 12 keys' in self.found(s), self.found(s))

    def test_no_air_while_both_hands_are_down(self):
        s = Score(); s.chain((1, 0, 3), (1.5, 0, 3)); s.chain((1, 9, 3), (1.5, 9, 3)); s.flick(1, 3, 3); s.flick(1, 6, 3)
        self.assertEqual([n.air for n in draft(self.pjsk(s))[0].notes], ['', ''])
        self.assertIn('both hands are held down', self.found(s, lambda c: setattr(c.notes[0], 'air', 'AIR')))
        s = Score(); s.chain((1, 0, 3), (1.5, 0, 3)); s.flick(1, 6, 3)   # one hand is free
        self.assertEqual([n.air for n in draft(self.pjsk(s))[0].notes], ['AIR'])

    def test_a_plate_that_stands_for_nothing(self):
        p = self.pjsk(self.beats()); c = draft(p)[0]
        c.crushes.append(Crush(round(2.1 * RES), 4, 8, 5, 1, 4, 8, 5, 38400, 'NON'))
        self.assertEqual(made_up(p, c), [round(2.1 * RES)])


class Build(Charts):
    def test_a_song(self):
        (self.dir / 'songs').mkdir(); (self.dir / 'scores').mkdir()
        (self.dir / 'songs/9999_append.py').write_text((ROOT / 'examples/demo_song.py').read_text())
        (self.dir / 'scores/9999_append.json').write_text(json.dumps(demo()))
        places = {'SONGS': self.dir / 'songs', 'SCORES': self.dir / 'scores', 'CHARTS': self.dir / 'charts', 'VERSIONS': self.dir / 'versions'}
        said = io.StringIO()
        with mock.patch.multiple(build, **places), contextlib.redirect_stdout(said):
            build.build('9999_append'); build.build('9999_append')
            chart = self.dir / 'charts/9999_append.c2s'; old = chart.read_bytes()
            chart.write_bytes(old.replace(b'TAP\t0\t0\t', b'TAP\t0\t1\t', 1)); build.build('9999_append')
        self.assertRegex(said.getvalue(), r'\w{16} new\n9999_append \w{16} unchanged\n9999_append \w{16} changed\n  measure 0: 1 records gone, 1 new\n$')
        self.assertEqual(len(load_c2s(chart).lines), 2)
        # The mark list of the web player, on this very version and on one nobody has.
        for version, remark in ((settings.digest(old), ''), ('0' * 16, 'not known here')):
            said = io.StringIO()
            with mock.patch.multiple(marks, CHARTS=places['CHARTS'], VERSIONS=places['VERSIONS'], local=dict), contextlib.redirect_stdout(said):
                marks.main(f'中二谱面标记 2 处\n\n[9999 APPEND demo] 专写谱 {version}\nM1.500 0:02.00 暂停 没法打\nM5.600 0:07.46 边打边按\n')
            self.assertIn('M1.500 0:02.00 暂停 没法打\n    1.000 CHR', said.getvalue())
            self.assertIn('AIR CRUSH', said.getvalue().split('M5.600')[1])
            self.assertIn(remark, said.getvalue())


class Constants(Charts):
    def test_kept_by_version_and_made_anew_with_the_code(self):
        (self.dir / '9999_append.c2s').write_text((ROOT / 'charts/0447_append.c2s').read_text())
        (self.dir / '9998_append.c2s').write_text('nothing')
        cache = self.dir / 'cache/constants.json'
        found = constants.constants(self.dir, cache)
        self.assertEqual(list(found), ['9999_append']); self.assertTrue(10 < found['9999_append'] < 16)
        with mock.patch.object(constants, 'ProcessPoolExecutor', side_effect=AssertionError('rated again')):
            self.assertEqual(constants.constants(self.dir, cache), found)
            with mock.patch.object(constants, 'code', lambda: 'other'), self.assertRaisesRegex(AssertionError, 'rated again'): constants.constants(self.dir, cache)

    def test_a_long_chart_counts_as_its_hardest_stretch(self):
        self.assertEqual(constants.pick({'constant': 14.66, 'alone': None}), 14.7)
        self.assertEqual(constants.pick({'constant': 14.66, 'alone': {'constant': 15.01}}), 15.0)
        self.assertEqual(constants.pick({'constant': 15.55, 'alone': {'constant': 15.44}}), round(15.55, 1))


class Bucket:
    """As much of an S3 client as publish.py asks for."""
    class exceptions:
        class ClientError(Exception):
            response = {'Error': {'Code': '404'}}
        class NoSuchKey(ClientError): pass

    def __init__(self): self.files, self.order = {}, []
    def get_object(self, Bucket, Key):
        if Key not in self.files: raise self.exceptions.NoSuchKey
        return {'Body': io.BytesIO(self.files[Key]), 'ContentEncoding': 'br'}
    def head_object(self, Bucket, Key):
        if Key not in self.files: raise self.exceptions.ClientError
    def put_object(self, Bucket, Key, Body, **_): self.files[Key] = Body; self.order.append(Key)


class Publish(Charts):
    def run_it(self, **options):
        said = io.StringIO()
        args = types.SimpleNamespace(**{'release': False, 'only': None, 'allow_remove': False, 'dry_run': False, **options})
        with mock.patch.object(publish, 'connect', lambda conf: (self.bucket, 'bucket')), contextlib.redirect_stdout(said):
            publish.publish({'test': 'try/', 'production': 'live/'}, args, self.dir, self.rated)
        return json.loads(said.getvalue())

    def test_to_the_test_folder_and_then_to_production(self):
        try: import brotli   # noqa: F401
        except ImportError: self.skipTest('needs brotli')
        self.bucket, self.rated = Bucket(), {'0001_append': 14.1, '0002_master': 13.2}
        index = lambda folder: json.loads(brotli.decompress(self.bucket.files[folder + 'version.json']))
        (self.dir / '0001_append.c2s').write_text('one'); (self.dir / '0002_master.c2s').write_text('two')
        self.assertEqual(self.run_it(dry_run=True)['changed'], ['0001_append', '0002_master']); self.assertEqual(self.bucket.files, {})
        with self.assertRaisesRegex(SystemExit, 'not on the test site'): self.run_it(release=True)
        self.assertEqual(self.run_it()['uploaded'], 2)
        self.assertEqual(self.bucket.order[-1], 'try/version.json')
        self.assertEqual(self.run_it()['changed'], [])
        self.assertEqual(self.run_it(release=True, only='0001_append')['target'], 1)
        self.assertEqual((index('try/')['constants'], index('live/')['constants']), (self.rated, {'0001_append': 14.1}))
        # Rated anew: the index is written again though no chart changed.
        self.rated = {**self.rated, '0001_append': 14.3}
        self.assertEqual(self.run_it(dry_run=True)['constantsChanged'], 1)
        self.assertEqual((self.run_it()['uploaded'], index('try/')['constants']['0001_append']), (0, 14.3))
        # A live chart in a version that is not here keeps its constant.
        (self.dir / '0002_master.c2s').write_text('three'); self.rated['0002_master'] = 9.9
        self.run_it(only='0001_append'); self.assertEqual(index('try/')['constants'], {'0001_append': 14.3, '0002_master': 13.2})
        (self.dir / '0002_master.c2s').unlink()
        with self.assertRaisesRegex(SystemExit, 'live but not here: 0002_master'): self.run_it()
        self.assertEqual(self.run_it(allow_remove=True)['dropped'], ['0002_master'])


class Repository(unittest.TestCase):
    def test_only_matching_conversions_are_committed(self):
        listed = subprocess.run(['git', '-C', str(ROOT), 'ls-files'], capture_output=True, text=True)
        if listed.returncode: self.skipTest('not a git checkout')
        files = set(listed.stdout.splitlines())
        expected = {'charts/' + Path(f).stem + '.c2s' for f in files if f.startswith('songs/') and f.endswith('.py')}
        actual = {f for f in files if f.lower().endswith('.c2s') or f.startswith('charts/')}
        self.assertEqual(expected, actual)
        private = [f for f in files if f.startswith(('.cache/', 'docs/charts/')) or
                   (f.lower().endswith(('.sus', '.json')) and f not in ('local.example.json', 'tools/rating.json'))]
        self.assertEqual(private, [])

    def test_every_script_has_a_generated_chart_and_one_preview(self):
        scripts = {p.stem for p in settings.SONGS.glob('*.py')}
        self.assertFalse([name for name in scripts if not settings.NAME.fullmatch(name)])
        listed = preview.LIST.read_text(encoding='utf-8')
        linked, names = preview.linked(listed)
        self.assertEqual(names, scripts)
        self.assertEqual(linked, listed)
        self.assertNotIn('](charts/', listed)
        for name in names:
            chart = settings.CHARTS / (name + '.c2s')
            self.assertTrue(chart.is_file() and not chart.is_symlink(), name)
            header = chart.read_bytes().splitlines()[:3]
            self.assertEqual(header, [b'VERSION\t1.13.00\t1.13.00', f'MUSIC\t{int(name.split("_")[0])}'.encode(),
                                      b'SEQUENCEID\t0'], name)

    def test_preview_links_round_trip(self):
        from urllib.parse import parse_qs, urlparse
        title = '歌 [edit] #1 & ? + /'
        row = '| `9999_append` | ' + title + ' | 0 | demo\n'
        sample = '| --- | --- | ---: | --- |\n' + row + '\n' + row
        linked, names = preview.linked(sample)
        self.assertEqual(names, {'9999_append'})
        self.assertEqual(preview.linked(linked)[0], linked)
        self.assertTrue(linked.endswith('\n' + row))
        url = linked.split('](', 1)[1].split(')', 1)[0]
        params = parse_qs(urlparse(url).query)
        self.assertEqual(params['title'], [title])
        self.assertEqual(params['url'], [preview.RAW + '9999_append.c2s'])
        self.assertRaises(ValueError, preview.link, '../a.c2s', title)
        self.assertRaises(ValueError, preview.linked, sample.replace('\n\n', '\n'))


class Hands(unittest.TestCase):
    """tools/hands.py plays a chart with two hands: made-up charts at 120 BPM, a beat 0.5 s."""

    def chart(self, notes=(), longs=(), lines=()):
        c = Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)])
        c.notes, c.longs, c.lines = list(notes), list(longs), list(lines)
        return c.sort()

    def broken(self, c): return [what for _, what in play(c)[0]]

    def test_two_hands_play_both_sides(self):
        notes = [Note('TAP', RES + k * RES // 8, 0 if k % 2 else 13, 3) for k in range(16)]
        self.assertEqual(self.broken(self.chart(notes)), [])

    def test_an_air_line_leaves_both_hands_to_the_floor(self):
        # Its hold is not judged strictly: under it both hands play on, taking turns to go up.
        held = Long('HLD', [(RES, 0, 4, True), (3 * RES, 0, 4, True)])
        start = Note('CHR', RES, 12, 4)
        tap = Note('TAP', RES + RES // 2, 13, 2)
        line = Line('CHR', [(RES, 12, 4, 5.0, False), (2 * RES, 12, 4, 5.0, False)])
        self.assertEqual(self.broken(self.chart([start, tap], [held], [line])), [])

    def test_an_air_down_does_not_lift_the_hand(self):
        # the other hand holds 13-16: 0-2 right after is the first hand's
        held = [Long('HLD', [(RES - RES // 4, 13, 3, True), (2 * RES, 13, 3, True)])]   # beyond the holding hand's reach
        notes = [Note('TAP', RES, 0, 4, air='ADW'), Note('TAP', RES + RES // 128, 0, 2)]   # 0.016 s on
        self.assertEqual(self.broken(self.chart(notes, held)), [])
        notes[0].air = 'AIR'
        self.assertGreater(len(self.broken(self.chart(notes, held))), 0)


if __name__ == '__main__': unittest.main()
