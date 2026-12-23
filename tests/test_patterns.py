"""tools/patterns.py on charts made up here: 150 BPM, so a measure is 1.6 s and 1/16 is 0.1 s."""
import contextlib
import dataclasses
import io
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'examples')]
import patterns   # noqa: E402
from c2s import RES, Chart, Long, Note, load_pjsk, save_c2s   # noqa: E402
from demo import demo   # noqa: E402
from draft import draft   # noqa: E402
from fingers import Performance, Touch, perform   # noqa: E402
from patterns import HINTS, KINDS, View, dimensions, find, points   # noqa: E402

BEAT = RES // 4
S16 = BEAT // 4


def chart(notes=(), longs=(), bpm=150.0):
    c = Chart(bpms=[(0, bpm)], mets=[(0, 4, 4)])
    c.notes, c.longs = list(notes), list(longs)
    return c.sort()


def taps(step, *cells, width=4, start=RES, kind='TAP', air=''): return [Note(kind, start + k * step, c, width, air=air) for k, c in enumerate(cells)]
def hold(a, b, cell, width): return Long('HLD', [(a, cell, width, True), (b, cell, width, True)])
def slide(*points): return Long('SLD', [(t, c, w, True) for t, c, w in points])


def played(c, hands, holding=''):
    """The notes of a chart by the hands named in order, and its long ones: what a rule says when the hands are given."""
    touches = [Touch(n.tick, n.tick, n.cell, n.width, n.kind, 'LR'.index(h), (2,), n.air, source=n) for n, h in zip(c.notes, hands, strict=True)]
    for l, h in zip(c.longs, holding, strict=True):
        touches.append(Touch(l.tick, l.last, *l.points[0][1:3], l.kind, 'LR'.index(h), (2,), held=[(l.tick, 'LR'.index(h), (2,))], source=l))
    return Performance(sorted(touches, key=lambda x: (x.tick, x.cell)), [], [], [])


def kinds(c, perf=None): return {p.kind for p in find(c, perf or perform(c))}
def size(c, kind, perf=None): return dimensions(c, perf or perform(c))[kind]
def only(c, kind, perf=None): return [p for p in find(c, perf or perform(c)) if p.kind == kind]


class Techniques(unittest.TestCase):
    def test_four_lanes_are_4k_and_narrow_keys_off_them_keyboard(self):
        order = (0, 2, 1, 3, 0, 1, 3, 2) * 3
        lanes, off = chart(taps(S16, *(4 * k for k in order))), chart(taps(S16, *(1 + 4 * k for k in order), width=3))
        self.assertIn('4k', kinds(lanes)); self.assertNotIn('Keyboard', kinds(lanes))
        self.assertIn('Keyboard', kinds(off)); self.assertNotIn('4k', kinds(off))
        [p] = only(lanes, '4k')
        self.assertEqual((p.start, p.end, p.hands, p.count), (RES, RES + 23 * S16, (0, 1), 24))

    def test_4k_slower_than_a_stream_is_not_4k(self):
        for step in (30, 2 * S16): self.assertNotIn('4k', kinds(chart(taps(step, *(0, 8, 4, 12) * 6))))

    def test_chords_on_the_lanes_are_4k_at_eight_notes_a_second(self):
        def stream(step, *rows): return chart([Note('TAP', RES + k * step, 4 * lane, 4) for k, row in enumerate(rows * 6) for lane in row])
        moving, staying = ((0, 2), (1, 3), (0, 3), (1, 2)), ((0, 2), (0, 2), (0, 3), (0, 3))
        self.assertGreater(size(stream(30, *moving), '4k'), 5)
        self.assertLess(size(stream(30, *staying), '4k'), size(stream(30, *moving), '4k') / 2)   # (that is 叠)
        self.assertNotIn('4k', kinds(stream(2 * BEAT // 3, *moving)))   # 7.5 notes a second
        off = chart([Note('TAP', n.tick, n.cell and n.cell - 2, 4) for n in stream(30, *moving).notes])
        self.assertNotIn('4k', kinds(off))

    def test_keys_as_wide_as_a_lane_off_the_lanes_are_4k_only_when_very_quick(self):
        def weave(step): return chart(taps(step, *(0, 6, 10, 4, 12, 2, 8, 6) * 4))
        self.assertNotIn('4k', kinds(weave(S16)))   # 0.1 s apart
        quick, lanes = weave(12), chart(taps(12, *(0, 8, 4, 12, 0, 4, 12, 8) * 4))   # 0.05 s
        self.assertGreater(size(quick, '4k'), 0)
        self.assertLess(size(quick, '4k'), 0.6 * size(lanes, '4k'))

    def test_the_same_keys_again_are_jacks_of_one_hand(self):
        c = chart(taps(S16 * 3 // 2, *(4,) * 8))
        self.assertGreater(size(c, 'Jacks', played(c, 'L' * 8)), 0)
        self.assertEqual(size(c, 'Jacks', played(c, 'LR' * 4)), 0)
        self.assertEqual(size(chart(taps(BEAT, *(4,) * 8)), 'Jacks'), 0)   # (0.4 s apart: no jack)

    def test_a_quick_column_is_for_two_hands_in_turn(self):
        c = chart(taps(S16, *(6,) * 12))
        self.assertGreater(size(c, 'Tateren', played(c, 'LR' * 6)), 0)
        self.assertEqual(size(c, 'Tateren', played(c, 'L' * 12)), 0)
        for n, some in ((2, False), (3, True)):   # two are no column
            short = chart(taps(S16, *(6,) * n))
            self.assertEqual('Tateren' in kinds(short, played(short, 'LRL'[:n])), some)
        stair = chart(taps(S16, *range(0, 12, 3), width=6))   # wide keys, each half over the last: they walk away
        self.assertNotIn('Tateren', kinds(stair, played(stair, 'LRLR')))

    def test_trills_with_two_hands_and_with_one(self):
        c = chart(taps(S16, *(3, 9) * 6))
        self.assertIn('Trill', kinds(c)); self.assertNotIn('Split Trill', kinds(c))
        both = chart(taps(S16, *(8, 12) * 5) + taps(2 * S16, *(0,) * 5))
        hands = ['L' if n.cell < 4 else 'R' for n in both.notes]
        self.assertIn('Split Trill', kinds(both, played(both, hands)))
        self.assertEqual(only(both, 'Split Trill', played(both, hands))[0].hands, (1,))
        alone = chart(taps(S16, *(8, 12) * 5))   # nothing beside it: two hands do it
        self.assertNotIn('Split Trill', kinds(alone, played(alone, 'R' * 10)))

    def test_a_trill_may_drift(self):
        c = chart(taps(S16, 0, 6, 1, 7, 2, 8, 3, 9, 4, 10))
        [p] = only(c, 'Trill')
        self.assertEqual(p.count, 10)

    def test_so_may_one_of_one_hand_as_long_as_the_hand_reaches_both_places(self):
        def split(*cells, left=(0, 0, 0)):   # over 12 keys in all, the left hand striking out of its way
            c = chart(taps(S16, *cells) + taps(3 * S16, *left, width=3, start=RES + S16 // 2))
            return only(c, 'Split Trill', played(c, ['L' if n.width == 3 else 'R' for n in c.notes]))
        [p] = split(4, 9, 5, 10, 6, 11, 7, 12)
        self.assertEqual((p.count, p.hands), (8, (1,)))
        [p] = split(4, 12, 7, 12, 7, 12, 7, 12)   # the first stroke is too far off for one hand
        self.assertEqual((p.start, p.count), (RES + S16, 7))
        self.assertEqual(split(3, 9, 3, 9, 3, 9, 3, 9), [])
        self.assertEqual(split(4, 9, 5, 10, 6, 11, 7, 12, left=(6, 8, 10)), [])   # within its keys, not beside them

    def test_no_stairs_and_trills_are_read_into_chords(self):
        c = chart([n for k in range(8) for n in taps(1, *(0,), start=RES + k * S16) + taps(1, 4, start=RES + k * S16) + taps(1, 8, start=RES + k * S16) + taps(1, 12, start=RES + k * S16)])
        self.assertFalse({'Rolls', 'Trill', 'Split Trill'} & kinds(c, played(c, 'LLRR' * 8)))
        self.assertIn('Jacks', kinds(c, played(c, 'LLRR' * 8)))

    def test_a_stair_is_a_roll_the_more_the_quicker(self):
        slow, quick = (chart([n for k in range(4) for n in taps(step, 0, 4, 8, 12, start=RES * (k + 1))]) for step in (S16, S16 * 2 // 3))
        self.assertGreater(size(quick, 'Rolls'), 3 * size(slow, 'Rolls'))

    def test_a_row_of_flicks_or_quick_keys_is_dragged_not_struck(self):
        for c in (chart(taps(S16 // 2, *range(0, 14, 2), width=3, kind='FLK')), chart(taps(8, *range(0, 14, 2), width=3, kind='CHR'))):
            self.assertIn('Tap Slides', kinds(c))
            self.assertFalse({'Trill', 'Rolls', '4k', 'Keyboard', 'Jacks', 'Train'} & kinds(c))

    def test_flicks_in_place_are_a_train(self):
        c = chart(taps(S16 // 2, *(4,) * 16, kind='FLK'))
        self.assertIn('Train', kinds(c)); self.assertFalse({'Tap Slides', 'Jacks', 'Tateren'} & kinds(c))
        short = chart(taps(S16 // 2, *(4,) * 4, kind='FLK'))
        self.assertGreater(size(c, 'Train'), 6 * size(short, 'Train'))
        self.assertNotIn('Train', kinds(chart(taps(BEAT, *(4,) * 16, kind='FLK'))))

    def test_keys_struck_behind_a_slide_that_crossed_are_xhanding(self):
        way = slide((RES, 0, 4), (RES + BEAT, 12, 4), (RES + 3 * BEAT, 12, 4))
        self.assertIn('Xhanding', kinds(chart(taps(BEAT // 2, 4, 4, 4, start=RES + BEAT), [way])))
        self.assertNotIn('Xhanding', kinds(chart(taps(BEAT // 2, 4, 4, 4, start=RES + BEAT), [hold(RES, RES + 3 * BEAT, 12, 4)])))

    def crossed(self, longs=(), holding=''):
        """出张 in four strikes in the middle that the hands are said to make crossed."""
        c = chart(taps(BEAT, 6, 6, 6, 6), longs)
        perf = played(c, 'LRLR', holding)
        for x in perf.touches: x.crossed = x.kind == 'TAP'
        return size(c, 'Xhanding', perf)

    def test_crossed_strikes_are_xhanding(self):
        c = chart(taps(BEAT, 6, 6, 6, 6))
        self.assertEqual(size(c, 'Xhanding', played(c, 'LRLR')), 0)
        self.assertGreater(self.crossed(), 1)
        pair = [hold(RES, 2 * RES, 0, 8), hold(RES, 2 * RES, 8, 8)]   # a hand that holds two cannot make room
        self.assertAlmostEqual(self.crossed(pair, 'LL') / self.crossed(pair[:1], 'L'), (1 + patterns.PINNED) / 2, delta=0.1)   # (half of them are the other hand's)
        self.assertGreaterEqual(self.crossed([hold(RES - BEAT, 3 * RES, 13, 3)], 'L'), self.crossed())   # the other one has to go round it

    def test_hands_that_need_not_be_crossed_hardly(self):
        both = [hold(RES - BEAT, 3 * RES, 0, 3), hold(RES - BEAT, 3 * RES, 13, 3)]   # each could as well hold the other one
        self.assertGreaterEqual(self.crossed(both, 'LR'), self.crossed())
        self.assertAlmostEqual(self.crossed(both, 'RL'), patterns.SWAPPED * self.crossed(both, 'LR'))
        self.assertLess(patterns.SWAPPED, 0.5)

    def test_a_flick_up_beside_a_key_that_comes_down_is_usao(self):
        def circles(down): return chart(taps(BEAT, *(0,) * 6, kind='FLK', air='AIR') + taps(BEAT, *(4,) * 6, air=down))
        self.assertGreater(size(circles('ADW'), 'USAO'), 3 * size(circles(''), 'USAO'))
        self.assertGreater(size(circles(''), 'USAO'), 0)
        self.assertNotIn('USAO', kinds(chart(taps(BEAT, *(0,) * 6, kind='FLK') + taps(BEAT, *(4,) * 6))))
        train = chart(taps(S16 // 2, *(0,) * 12, kind='FLK', air='AIR'))   # rubbed in place, not circled
        self.assertIn('Train', kinds(train)); self.assertNotIn('USAO', kinds(train))

    def test_cyaegha_needs_the_air_to_change_sides(self):
        def seesaw(sides):
            notes = []
            for k, side in enumerate(sides):
                t = RES + k * BEAT
                notes += [Note('TAP', t, 0, 4, air='AIR' if side == 'L' else ''), Note('TAP', t, 12, 4, air='AIR' if side == 'R' else ''), Note('TAP', t + BEAT // 2, 6, 4)]
            return chart(notes)
        self.assertGreater(size(seesaw('LRLRLR'), 'Cyaegha'), 3 * size(seesaw('LLLLLL'), 'Cyaegha'))

    def test_a_chord_for_the_hand_that_stays_down_is_cyaegha_too(self):
        def ending(sides, step=S16 * 3 // 2, below=(3, 9), air='AIR'):   # three keys, the AIR on one side; two keys; three keys ...
            notes = []
            for k, side in enumerate(sides):
                t = RES + 2 * k * step
                notes += [Note('CHR', t, c, 4, air=air if (c < 8) == (side == 'L') else '') for c in ((0, 4, 12) if side == 'L' else (0, 8, 12))]
                notes += [Note('TAP', t + step, c, 4) for c in below]
            return chart(notes + [Note('TAP', RES + 2 * len(sides) * step, 6, 4)])
        def alone(c): return [[side for _, side in run] for run in patterns.alone(View(c, perform(c)))]
        self.assertEqual(alone(ending('LRLLRL')), [[0, 1, 0, 0, 1, 0]])
        for c in (ending('LR'), ending('LRLR', step=BEAT), ending('LRLR', below=(6,)), ending('LRLR', below=(4, 6)), ending('LRLR', air='')): self.assertEqual(alone(c), [])
        self.assertGreater(size(ending('LRLRLR'), 'Cyaegha'), 1.3 * size(ending('LLLLLL'), 'Cyaegha'))
        wide = (1, 10)   # (no longer the middle: only the chords count)
        self.assertGreater(size(ending('LRLLRL', below=wide), 'Cyaegha'), size(ending('LRLRLR', below=wide), 'Cyaegha'))   # which hand goes has to be learnt by heart
        def lifted(sides, **kw): v = View(c := ending(sides, **kw), perform(c)); return patterns.forced(v)   # whose hands do not take turns are both lifted, at every chord
        for sides in ('LRLRLR', 'LLLLLL'): self.assertEqual(lifted(sides), {})
        self.assertTrue(lifted('LRLLRL')); self.assertEqual({side for _, side in lifted('LRLLRL')}, {0, 1})
        self.assertGreater(size(ending('LRLLRL' * 6), 'Stamina'), 1.3 * size(ending('LRLRLR' * 6), 'Stamina'))

    def test_small_notes(self):
        def keys(width, kind='TAP'): return chart(taps(BEAT // 2, *(3, 10) * 6, width=width, kind=kind))
        self.assertEqual(only(keys(2), 'Small Notes')[0].count, 12)
        self.assertNotIn('Small Notes', kinds(keys(3)))
        self.assertGreater(size(keys(1), 'Small Notes'), size(keys(2), 'Small Notes'))
        self.assertGreater(size(keys(2), 'Small Notes'), size(keys(2, 'CHR'), 'Small Notes'))   # an ExTAP forgives the time

    def test_an_anchor_is_struck_by_the_hand_that_holds_and_beside_what_it_holds(self):
        c = chart(taps(BEAT // 2, *(4,) * 8) + taps(BEAT // 2, *(12,) * 8), [hold(RES - BEAT, 2 * RES, 0, 4)])
        self.assertIn('Anchor Hold', kinds(c))
        tied = played(c, 'LR' * 8, 'L')
        near = only(c, 'Anchor Hold', tied)[0]
        self.assertEqual((near.hands, near.count), ((0,), 8))
        free = played(c, 'R' * 16, 'L')   # beside it all the same, but the other hand's
        self.assertAlmostEqual(only(c, 'Anchor Hold', free)[0].strength, near.strength / 2)
        self.assertNotIn('Anchor Hold', kinds(chart(taps(BEAT // 2, *(4,) * 8))))

    def test_stamina_is_many_strokes_for_long(self):
        def stream(step, seconds):
            c = chart(taps(step, *(0, 8, 4, 12) * int(seconds * 60 / step)))   # (240 ticks a second)
            return c, 'Stamina', played(c, 'LR' * (len(c.notes) // 2))
        for step in (BEAT, 32): self.assertEqual(size(*stream(step, 120)), 0)   # four strokes a second of a hand go on for ever
        short, long, twice = (size(*stream(16, seconds)) for seconds in (10, 60, 120))   # seven and a half do not
        self.assertGreater(short, 0); self.assertGreater(long, 20 * short)   # an arm is not tired at once
        self.assertTrue(1.3 * long < twice < 1.8 * long)   # and what goes on for longer counts, but not in full
        self.assertGreater(size(*stream(S16 * 2 // 3, 60)), 4 * size(*stream(S16, 60)))   # half as fast again tires far more
        burst = size(*stream(12, 10))   # ten a second
        self.assertGreater(burst, short); self.assertLess(burst, twice)
        spans = [(p.end - p.start) / 240 for p in only(*stream(16, 60))]
        self.assertGreater(len(spans), 3); self.assertLessEqual(max(spans), patterns.LONG)   # cut, to say where

    def test_a_scroll_that_stands_still_is_a_hint_and_no_dimension(self):
        c = chart(taps(BEAT, 0, 8, 4, 12))
        c.sfl.append((RES, BEAT, 0.0))
        [p] = only(c, 'Gimmick')
        self.assertEqual((p.start, p.end), (RES, RES + BEAT))
        self.assertNotIn('Gimmick', dimensions(c, perform(c)))


class More(unittest.TestCase):
    def test_speed(self):
        self.assertGreater(size(chart(taps(S16 * 2 // 3, *(0, 8, 4, 12) * 6)), 'speed'), 2 * size(chart(taps(S16, *(0, 8, 4, 12) * 6)), 'speed'))
        self.assertEqual(size(chart(taps(BEAT, *(0, 8, 4, 12) * 6)), 'speed'), 0)

    def test_chords(self):
        two = chart(taps(BEAT, *(0,) * 4) + taps(BEAT, *(12,) * 4))
        four = chart([n for c in (0, 4, 8, 12) for n in taps(BEAT, *(c,) * 4)])
        self.assertEqual(size(two, 'chords'), 0); self.assertGreater(size(four, 'chords'), 0)
        again = chart([n for c in (0, 4, 8, 12) for n in taps(BEAT // 2, *(c,) * 4)])   # two keys again by the same hand
        self.assertGreater(size(again, 'chords', played(again, 'LLRR' * 4)), 1.5 * size(four, 'chords', played(four, 'LLRR' * 4)))

    def test_airs_and_keys_that_bring_the_hand_down(self):
        self.assertEqual(size(chart(taps(BEAT, 0, 8, 0, 8)), 'AIR'), 0)
        far, near = (size(chart(taps(step, *(4,) * 8, air='AIR')), 'AIR') for step in (2 * BEAT, BEAT // 2))
        self.assertGreater(far, 0); self.assertGreater(near, far)
        self.assertGreater(size(chart(taps(BEAT, 0, 8, 0, 8, air='ADW')), 'AIR'), 0)

    def test_a_drag_along_airs_lifts_the_hand_once(self):
        c = chart(taps(8, *range(0, 14, 2), width=3, kind='CHR', air='AIR'))
        perf = played(c, 'L' * 7)
        perf.lifts.extend((n.tick, 0) for n in c.notes)
        self.assertEqual(sum(p.count for p in only(c, 'AIR', perf)), 1)

    def test_rhythm(self):
        def at(*ticks): return chart([Note('TAP', RES + t, 12 * (k % 2), 4) for k, t in enumerate(ticks)])
        self.assertEqual(size(at(*range(0, 480, 48)), 'rhythm'), 0)
        self.assertGreater(size(at(0, 48, 80, 112, 144, 192), 'rhythm'), size(at(0, 48, 72, 96, 120, 168), 'rhythm'))   # triplets, halves

    def test_moves_are_wide(self):
        near, wide = chart(taps(BEAT, *(0, 3) * 4, width=3)), chart(taps(BEAT, *(0, 9) * 4, width=3))
        hands = 'L' * 8
        self.assertEqual(size(near, 'move', played(near, hands)), 0); self.assertGreater(size(wide, 'move', played(wide, hands)), 0)
        self.assertEqual(size(wide, 'move', played(wide, 'LR' * 4)), 0)   # each hand stays where it is

    def test_a_slide_moves_the_hand_and_a_scribble_hardly(self):
        def zigzag(step): return chart(longs=[slide(*((RES + k * step, 12 * (k % 2), 4) for k in range(192 // step + 1)))])
        wide, scribble = zigzag(BEAT // 4), zigzag(4)
        self.assertGreater(size(wide, 'move'), 0); self.assertLess(3 * size(scribble, 'move'), size(wide, 'move'))
        self.assertEqual(size(chart(longs=[slide((RES, 0, 4), (RES + BEAT, 2, 4))]), 'move'), 0)

    def test_a_slide_that_only_shakes_does_not_move_the_hand(self):
        there = lambda step, back, far=5: size(chart(longs=[slide((RES, 0, 4), (RES + step, far, 4), (RES + 2 * step, back, 4))]), 'move')
        self.assertEqual(there(S16, 0), 0)          # there and back within 0.2 s
        self.assertGreater(there(BEAT, 0), 0)       # in time to follow it
        self.assertGreater(there(S16, 0, 12), 0)    # too far to rest on it
        self.assertGreater(there(S16, 12), 0); self.assertGreater(there(S16, 4), 0)   # goes on, or stays there

    def test_holds_count_what_is_struck_meanwhile(self):
        run = taps(BEAT, 8, 12, 8)
        self.assertEqual(size(chart(run), 'holds'), 0)
        one, two = hold(RES - BEAT, 2 * RES, 0, 4), hold(RES - BEAT, 2 * RES, 4, 4)
        self.assertGreater(size(chart(run, [one, two]), 'holds'), size(chart(run, [one]), 'holds'))
        over = chart(taps(BEAT, 0, 0, 0), [one])   # on the keys that are held (敷)
        self.assertGreater(size(over, 'holds'), size(chart(run, [one]), 'holds'))


class Naming(unittest.TestCase):
    """worth_naming(): the passages worth a name on a picture."""
    def passage(self, kind, a, b, strength=2.0, count=20): return patterns.Passage(kind, a, b, (0, 1), count, strength)

    def test_a_more_specific_name_explains_the_general_one(self):
        fast, drag = self.passage('speed', 0, 400), self.passage('Tap Slides', 0, 300)
        self.assertEqual(patterns.worth_naming([drag, fast]), [drag])
        self.assertEqual(patterns.worth_naming([fast, drag]), [drag])
        self.assertEqual(patterns.worth_naming([fast]), [fast])
        for other in (self.passage('Tap Slides', 0, 150),          # less than half of it
                      self.passage('Tap Slides', 500, 900),        # elsewhere
                      self.passage('Tap Slides', 0, 300, 0.6),     # much easier than what it would explain
                      self.passage('holds', 0, 300)):              # another thing altogether
            self.assertEqual(patterns.worth_naming([fast, other]), [fast, other])
        two = [self.passage('Trill', 0, 110), self.passage('Rolls', 150, 260)]   # together half of it
        self.assertEqual(patterns.worth_naming([*two, fast]), two)

    def test_slight_passages_are_not_named(self):
        self.assertEqual(patterns.worth_naming([self.passage('Trill', 0, 100, 1.0, 3), self.passage('Rolls', 0, 900, 0.2, 90), self.passage('holds', 0, 900, 0.9, 90)]), [])
        self.assertEqual(len(patterns.worth_naming([self.passage('Trill', 0, 100, 0.8, 9)])), 1)

    def test_a_scroll_is_never_the_name_of_a_place(self):
        self.assertEqual(patterns.worth_naming([self.passage('Gimmick', 0, 400, 9.0)]), [])

    def test_it_takes_what_find_gives_and_changes_nothing(self):
        c = made()
        passages = find(c, perform(c))
        before = [dataclasses.astuple(p) for p in passages]
        named = patterns.worth_naming(passages)
        self.assertTrue(named); self.assertLess(len(named), len(passages))
        self.assertTrue(all(any(p is q for q in passages) for p in named))
        self.assertEqual([p.start for p in named], sorted(p.start for p in named))
        self.assertEqual([dataclasses.astuple(p) for p in passages], before)
        self.assertEqual(patterns.worth_naming([]), [])

    def test_the_tables_name_only_kinds(self):
        self.assertLessEqual({*patterns.EXPLAINS, *(k for v in patterns.EXPLAINS.values() for k in v), *patterns.GENERAL, *HINTS}, set(KINDS))
        self.assertEqual(set(patterns.ORDINARY), set(KINDS))
        self.assertEqual(set(patterns.RELIABLE), set(KINDS) - set(HINTS))
        text = (Path(__file__).parents[1] / 'docs/rating.md').read_text(encoding='utf-8').split('## 每种配置的意思')[1].split('\n## ')[0]   # what each means, in the docs
        told = [line.split('|')[1].strip() for line in text.splitlines() if line.startswith('|')][2:]
        self.assertEqual(sorted(told), sorted([*(n for k, n in KINDS.items() if k not in HINTS), '慢速']))
        for x in patterns.RELIABLE.values(): self.assertTrue(0 < x <= 1)


def ordinary():
    """{kind: (a chart with one passage of it, the hands, which hand holds, the strength it has)}"""
    eighth, held = BEAT // 2, [hold(RES - BEAT, 2 * RES, 0, 4)]
    circle, seesaw = [], []
    for k in range(6):
        t, side = RES + 2 * k * eighth, k % 2
        circle += [Note('FLK', t, 0, 4, air='AIR'), Note('TAP', t, 4, 4, air='ADW')]
        seesaw += [Note('TAP', t, 0, 4, air='' if side else 'AIR'), Note('TAP', t, 12, 4, air='AIR' if side else ''), Note('TAP', t + eighth, 6, 4)]
    return {
        '4k': (chart(taps(S16, *(0, 8, 4, 12, 0, 12, 4, 8) * 3)), 'LR' * 12, '', 1.22),
        'Keyboard': (chart(taps(S16, *(1, 9, 5, 12, 2, 10, 6, 13) * 3, width=3)), 'LR' * 12, '', 4.55),
        'Jacks': (chart(taps(S16 * 3 // 2, *(4,) * 8)), 'L' * 8, '', 2.13),
        'Trill': (chart(taps(S16, *(3, 9) * 8)), 'LR' * 8, '', 0.69),
        'Rolls': (chart(taps(S16, 0, 4, 8, 12, 8, 4, 0)), 'LRLRLRL', '', 0.49),
        'USAO': (chart(circle), 'LL' * 6, '', 4.1),
        'Cyaegha': (chart(seesaw), 'LRL' * 6, '', 1.29),
        'Split Trill': (chart(taps(S16, *(8, 12) * 5) + taps(2 * S16, *(0,) * 5)), 'LRR' * 5, '', 1.03),
        'Tateren': (chart(taps(S16, *(6,) * 12)), 'LR' * 6, '', 1.15),
        'Small Notes': (chart(taps(eighth, *(3, 10) * 6, width=2)), 'LR' * 6, '', 0.96),
        'Tap Slides': (chart(taps(8, *range(0, 14, 2), width=2, kind='CHR')), 'L' * 7, '', 1.04),
        'Train': (chart(taps(S16 * 3 // 4, *(4,) * 12, kind='FLK')), 'L' * 12, '', 0.88),
        'Anchor Hold': (chart(taps(eighth, *(4,) * 8), held), 'L' * 8, 'L', 0.67),
        'Stamina': (chart(taps(16, *(0, 8, 4, 12) * 36)), 'LR' * 72, '', 0.32),
        'Gimmick': (scrolled(), 'LRLR', '', 0.72),
        'speed': (chart(taps(S16 * 5 // 6, *(0, 8, 4, 12) * 6)), 'LR' * 12, '', 0.61),
        'chords': (chart([n for a in (0, 4, 8, 12) for n in taps(eighth, *(a,) * 8)]), 'LLRR' * 8, '', 1.94),
        'rhythm': (chart([Note('TAP', RES + t, 12 * (k % 2), 4) for k, t in enumerate((0, 48, 80, 112, 144, 192))]), 'LR' * 3, '', 1.88),
        'AIR': (chart(taps(BEAT, 0, 8, 0, 8, air='ADW')), 'LRLR', '', 1.37),
        'Xhanding': (chart(taps(eighth, 4, 4, 4, start=RES + BEAT), [slide((RES, 0, 4), (RES + BEAT, 12, 4), (RES + 3 * BEAT, 12, 4))]), 'RRR', 'L', 1),
        'move': (chart(taps(BEAT, *(0, 9) * 4, width=3)), 'L' * 8, '', 1.06),
        'holds': (chart(taps(eighth, *(8, 12) * 4), held), 'R' * 8, 'L', 0.85)}


def scrolled():
    c = chart(taps(BEAT, 0, 8, 4, 12))
    c.sfl.append((RES, RES, 0.5))
    return c


class Dimensions(unittest.TestCase):
    def test_how_strong_a_plain_passage_of_each_is(self):
        """Holds ORDINARY and the rules fast: 1 is what is ordinary in official charts, so none of these is far from it."""
        self.assertEqual(set(ordinary()), set(KINDS))
        for kind, (c, hands, holding, strength) in ordinary().items():
            got = max((p.strength for p in only(c, kind, played(c, hands, holding))), default=0)
            self.assertTrue(strength / 1.5 < got < strength * 1.5, (kind, got))

    def test_the_fullest_fifty_seconds_or_so_count(self):
        c = chart(taps(BEAT, 0))
        one = lambda n: sum(points(c, [patterns.Passage('Trill', k * 240, k * 240, (0, 1), 1, 1.0) for k in range(n)]))   # (240 ticks a second)
        self.assertAlmostEqual(one(1), 1); self.assertGreater(one(10), 9)
        self.assertTrue(40 < one(1000) < 60, one(1000))

    def test_they_grow_with_how_much_and_how_hard_but_not_without_end(self):
        def trill(n, step=S16):
            c = chart(taps(step, *(3, 9) * n))
            return size(c, 'Trill', played(c, 'LR' * n))
        self.assertGreater(trill(16), trill(8)); self.assertGreater(trill(8, S16 * 5 // 6), trill(8))
        minute, two, ten = (trill(300 * m) for m in (1, 2, 10))
        self.assertGreater(two, minute); self.assertLess(two, 1.6 * minute); self.assertLess(ten, 1.2 * two)

    def test_an_easy_rest_of_the_chart_does_not_change_them(self):
        hard = taps(S16, *(3, 9) * 12)
        slow = taps(2 * BEAT, *(0, 12) * 60, start=6 * RES)
        self.assertAlmostEqual(size(chart(hard + slow), 'Trill'), size(chart(hard), 'Trill'))

    def test_the_points_of_the_passages_add_up_to_them(self):
        c = made()
        perf = perform(c)
        passages = find(c, perf)
        sums = dict.fromkeys(KINDS, 0.0)
        for p, x in zip(passages, points(c, passages), strict=True): sums[p.kind] += x
        for kind, x in dimensions(c, perf).items(): self.assertAlmostEqual(x, sums[kind])
        self.assertEqual(set(KINDS) - set(dimensions(c, perf)), set(HINTS))

    def test_time_counts_not_measures(self):
        a, b = chart(taps(S16, *(3, 9) * 8)), chart(taps(S16 * 2, *(3, 9) * 8), bpm=300.0)
        self.assertGreater(size(a, 'Trill'), 0); self.assertAlmostEqual(size(a, 'Trill'), size(b, 'Trill'), places=6)
        c = chart(taps(S16, *(3, 9) * 8, start=2 * RES) + taps(S16 * 2, *(3, 9) * 8, start=5 * RES))
        c.bpms.append((3 * RES, 300.0))   # the second trill is as quick as the first
        first, second = only(c, 'Trill')
        self.assertAlmostEqual(first.strength, second.strength)
        view = View(c, perform(c))
        for t in (0, 2 * RES, 3 * RES, 3 * RES + 7, 6 * RES): self.assertAlmostEqual(view.sec(t), c.seconds(t))


def made(seed=1, notes=250):
    """A chart of random keys, and a few long notes: not one a person would write."""
    r = random.Random(seed)
    out, longs, t = [], [], RES
    for _ in range(notes):
        w = r.choice((1, 2, 3, 4, 4, 6, 16))
        out.append(Note(r.choice(('TAP', 'TAP', 'CHR', 'FLK')), t, r.randrange(17 - w), w, air=r.choice(('', '', '', 'AIR', 'ADW'))))
        if r.random() < 0.15:
            a, b = r.randrange(13), r.randrange(13)
            longs.append(slide((t, a, 4), (t + r.choice((48, 96, 144)), b, 4)))
        t += r.choice((0, 12, 12, 24, 24, 48, 96))
    return chart(out, longs)


class Whole(unittest.TestCase):
    def test_passages_are_sound_on_anything(self):
        for seed in range(6):
            c = made(seed)
            passages = find(c, perform(c))
            self.assertEqual([p.start for p in passages], sorted(p.start for p in passages))
            for p in passages:
                self.assertIn(p.kind, KINDS); self.assertLessEqual(p.start, p.end)
                self.assertGreater(p.count, 0); self.assertGreaterEqual(p.strength, 0); self.assertIn(p.hands, ((0,), (1,), (0, 1)))

    def test_an_empty_chart_and_one_note(self):
        self.assertEqual(find(chart(), perform(chart())), [])
        self.assertEqual(set(dimensions(chart(), perform(chart())).values()), {0.0})
        self.assertLess(sum(dimensions(c := chart(taps(1, 6)), perform(c)).values()), 0.01)

    def test_the_command_line(self):
        def run(*args):
            out = io.StringIO()
            with mock.patch('sys.argv', ['patterns.py', *map(str, args)]), contextlib.redirect_stdout(out): patterns.main()
            return out.getvalue()
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'made.c2s'
            save_c2s(chart(taps(S16, *(3, 9) * 6) + taps(S16, *(0, 8, 4, 12) * 3, start=3 * RES)), path)
            text = run(path)
            self.assertIn('交互 ', text); self.assertIn('4K ', text); self.assertIn('1.00-1.69 LR ×12', text)
            text = run('--kind', '交互', '--all', path)
            self.assertIn('交互', text); self.assertNotIn('4K', text)
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()): run('--kind', 'nothing', path)

    def test_a_chart_draft_makes(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'demo.json'
            path.write_text(json.dumps(demo()), encoding='utf-8')
            c, _ = draft(load_pjsk(path))
        self.assertTrue(find(c, perform(c)))


if __name__ == '__main__':
    unittest.main()
