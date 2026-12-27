"""tools/fingers.py on charts made up here: 120 BPM, so a measure is 2 s and 1/16 is 0.125 s."""
import contextlib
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
import fingers   # noqa: E402
from c2s import RES, Chart, Line, Long, Note, load_pjsk, save_c2s   # noqa: E402
from demo import Score, demo   # noqa: E402
from draft import draft   # noqa: E402
from edit import Edit   # noqa: E402
from fingers import INDEX, LITTLE, MIDDLE, THUMB, perform   # noqa: E402
from hands import play   # noqa: E402

BEAT = RES // 4


def chart(notes=(), longs=(), lines=()):
    c = Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)])
    c.notes, c.longs, c.lines = list(notes), list(longs), list(lines)
    return c.sort()


def taps(step, *cells, width=3, start=RES, kind='TAP'): return [Note(kind, start + k * step, c, width) for k, c in enumerate(cells)]
def hold(a, b, cell, width): return Long('HLD', [(a, cell, width, True), (b, cell, width, True)])
def slide(*points, air=''): return Long('SLD', [(t, c, w, True) for t, c, w in points], air=air)


def mirror(c):
    flip = lambda p: (p[0], 16 - p[1] - p[2], *p[2:])
    return chart([Note(n.kind, n.tick, 16 - n.cell - n.width, n.width, air=n.air) for n in c.notes], [Long(l.kind, [flip(p) for p in l.points]) for l in c.longs])


def some(seed, notes=60):
    """A chart of random keys, and a few long notes: not one a person would write."""
    r = random.Random(seed)
    out, longs, t = [], [], RES
    for _ in range(notes):
        w = r.choice((2, 3, 4, 4, 6))
        out.append(Note(r.choice(('TAP', 'TAP', 'FLK')), t, r.randrange(17 - w), w, air=r.choice(('', '', '', 'AIR'))))
        if r.random() < 0.15: longs.append(hold(t, t + r.choice((48, 96, 144)), r.randrange(13), 3))
        t += r.choice((24, 24, 48, 48, 96))
    return chart(out, longs)


class Fingers(unittest.TestCase):
    def hands(self, c, kinds=('TAP', 'CHR', 'FLK')): return ''.join('LR'[x.hand] for x in perform(c).touches if x.kind in kinds)

    def test_a_trill_and_a_stream_alternate_the_hands(self):
        self.assertEqual(self.hands(chart(taps(BEAT // 6, *(4, 9) * 8))), 'LR' * 8)
        hands = self.hands(chart(taps(BEAT // 6, 2, 9, 5, 12, 3, 10, 1, 8, 4, 11, 5, 9)))
        self.assertEqual(hands, 'LR' * 6)
        self.assertFalse(any(x.crossed for x in perform(chart(taps(BEAT // 6, *(4, 9) * 8))).touches))

    def test_a_jack_is_one_hand_s_until_it_is_fast(self):
        self.assertEqual(len(set(self.hands(chart(taps(BEAT // 2, *[3] * 8))))), 1)   # 0.25 s
        fast = self.hands(chart(taps(BEAT // 6, *[6] * 12)))                           # 0.083 s
        self.assertIn(fast, ('LR' * 6, 'RL' * 6))

    def test_a_trill_beside_a_long_note_is_the_other_hand_s(self):
        c = chart(taps(BEAT // 4, *(8, 12) * 6, start=RES + BEAT), [hold(RES, 3 * RES, 0, 3)])
        p = perform(c)
        self.assertEqual(self.hands(c), 'R' * 12)
        down = [x.fingers[0] for x in p.touches if x.kind == 'TAP']
        self.assertEqual(down, down[:2] * 6)       # two fingers in turn
        self.assertLess(down[0], down[1])          # the one nearer the thumb on the left key
        longest, trills = fingers.runs(c, p)
        self.assertEqual((longest[0], [(x[2], x[3]) for x in trills]), (12, [(1, 12)]))

    def test_neighbouring_keys_go_to_neighbouring_fingers(self):
        for cells, hand, way in (((11, 12, 13), 1, 1), ((4, 3, 2), 0, 1), ((13, 12, 11), 1, -1), ((2, 3, 4), 0, -1)):
            with self.subTest(cells=cells):
                c = chart(taps(BEAT // 6, *cells, width=1), [hold(RES, 2 * RES, 14 if hand == 0 else 0, 2)])
                got = [x for x in perform(c).touches if x.kind == 'TAP']
                self.assertEqual({x.hand for x in got}, {hand})
                a, b, d = [x.fingers[0] for x in got]
                self.assertEqual((b - a, d - b), (way, way))

    def test_long_notes(self):
        # One at each side and keys between: each hand holds its own with an outer finger, strikes inwards.
        c = chart([Note('TAP', RES + BEAT * k, 4 if k % 2 else 9, 3) for k in range(1, 7)], [hold(RES, 3 * RES, 0, 3), hold(RES, 3 * RES, 13, 3)])
        p = perform(c)
        self.assertEqual([x.hand for x in p.touches if x.held], [0, 1])
        self.assertEqual(self.hands(c), 'LRLRLR')
        for x in p.touches:
            if not x.held: self.assertLess(x.fingers[0], next(y for y in p.touches if y.held and y.hand == x.hand).fingers[0])
        for x in p.touches:
            if x.held: self.assertEqual((x.held, x.end), ([(x.tick, x.hand, x.fingers)], 3 * RES))

    def test_a_long_note_is_passed_on(self):
        # The left hand holds one at first; the right hand's slide then goes to the left, and all there is to strike is on the right.
        c = chart(taps(BEAT // 2, *[12] * 5, start=RES + 3 * BEAT), [hold(RES, RES + BEAT, 2, 3), slide((RES, 12, 3), (RES + BEAT, 12, 3), (RES + 2 * BEAT, 1, 3), (3 * RES, 1, 3))])
        p = perform(c)
        moved = next(x for x in p.touches if x.kind == 'SLD')
        self.assertEqual([h[1] for h in moved.held], [1, 0])
        self.assertTrue(RES + BEAT < moved.held[1][0] <= RES + 3 * BEAT and moved.held[1][2])
        self.assertEqual(self.hands(c), 'R' * 5)

    def test_one_hand_holds_two_that_meet_while_the_other_goes_round(self):
        # Two wide ones over the whole slider, an AIR now at one side and now at the other, keys in the middle between them:
        # a hand that holds cannot go up, so one holds both and strikes the middle (TECHNOPOLIS 2085, Gate of Fate).
        def play(air, step=BEAT // 2, sides=(10, 0), middle=6):
            beats = range(1, 13)
            c = chart([Note('CHR' if k % 2 else 'TAP', RES + step * k, sides[k // 2 % 2] if k % 2 else middle, 6 if k % 2 else 4, air if k % 2 else '') for k in beats],
                      [hold(RES, RES + step * 13, 0, 8), hold(RES, RES + step * 13, 8, 8)])
            p = perform(c)
            return fingers.posts(c, c.seconds), [x for x in p.touches if x.held], [x for x in p.touches if not x.held]
        found, held, struck = play('AIR')
        self.assertEqual(len(found), 1)
        at = lambda x: [h for t, h, _ in x.held if t <= RES + BEAT][-1]
        self.assertEqual(at(held[0]), at(held[1])); keeps = at(held[0])
        self.assertTrue(all(x.hand == (keeps if x.width == 4 else 1 - keeps) for x in struck), [(x.cell, x.hand) for x in struck])
        self.assertTrue(any(x.crossed for x in struck))
        # With no AIR each hand holds its own, and so it does where one hand has no time to go round, or nothing comes in the middle.
        for kw in (dict(air=''), dict(air='AIR', step=BEAT // 6), dict(air='AIR', middle=2)):
            with self.subTest(**kw): self.assertEqual(play(**kw)[0], [])
        _, held, _ = play('')
        self.assertEqual({at(x) for x in held}, {0, 1})

    def test_a_trill_keeps_two_fingers(self):
        # 0.083 s: the finger that struck a key strikes it again, no third one joins in.
        c = chart(taps(BEAT // 6, *(9, 11) * 8, width=2, start=RES + BEAT), [hold(RES, 3 * RES, 0, 3)])
        down = [x.fingers[0] for x in perform(c).touches if x.kind == 'TAP']
        self.assertEqual(down, down[:2] * 8)

    def test_fingers_do_not_pass_over_each_other(self):
        c = chart(taps(BEAT // 6, *[8, 9, 10, 11, 10, 9] * 2, width=1, start=RES + BEAT), [hold(RES, 3 * RES, 0, 3)])
        self.assertEqual([x.fingers[0] for x in perform(c).touches if x.kind == 'TAP'], [2, 3, 4, 5, 4, 3] * 2)
        # On top of a long note there has to be room for both before a finger goes to its other side.
        self.assertEqual(len(list(fingers.orders([(0, 3), (2, 5)]))), 1)
        self.assertEqual(len(list(fingers.orders([(0, 3), (1, 4)]))), 2)

    def test_a_finger_that_holds_presses_nothing_else(self):
        c = chart([], [hold(RES, 2 * RES, 0, 3), hold(RES, 2 * RES, 8, 4), hold(RES + BEAT, 2 * RES, 8, 4)])
        _, first, second = perform(c).touches
        self.assertEqual((first.hand, second.hand), (1, 1))
        self.assertNotEqual(first.fingers, second.fingers)

    def test_a_slide_that_moves_keeps_its_finger(self):
        way = (5, 9, 13, 9, 5) * 3
        c = chart([], [slide(*[(RES + 24 * k, a, 4) for k, a in enumerate(way)]), slide(*[(RES + 24 * k + 12, a - 5, 4) for k, a in enumerate(way)]), hold(RES, 3 * RES, 0, 2)])
        for x in perform(c).touches:
            for a, b in zip(x.held, x.held[1:]): self.assertNotEqual(a[1], b[1], (x.kind, x.held))   # passed on, or as it was

    def test_a_chord_between_two_long_notes_is_both_hands(self):
        for a, b, width, side in ((3, 8, 3, 2), (3, 8, 4, 3), (3, 9, 4, 3)):
            c = chart([Note('TAP', RES + BEAT // 2 * k, q, width) for k in range(1, 6) for q in (a, b)], [hold(RES, 2 * RES, 0, side), hold(RES, 2 * RES, 16 - side, side)])
            with self.subTest(keys=(a, b, width)): self.assertEqual(self.hands(c), 'LR' * 5)
        # Each hand holds two with its outer fingers and strikes between them: so much a key struck, not a note held.
        c = chart([Note('CHR', 2 * RES + BEAT * k, a, 4) for k in range(3) for a in (2, 10)], [hold(RES, 4 * RES, a, 4) for a in (0, 4, 8, 12)])
        self.assertEqual(self.hands(c), 'LR' * 3)

    def test_the_outer_long_note_is_under_the_little_finger(self):
        # One at each edge: the hands lie turned outwards, the thumb strikes what is between.
        inside = [Note('TAP', RES + BEAT * k, (4, 9)[k % 2], 3) for k in range(1, 7)]
        for x in perform(chart(inside, [hold(RES, 3 * RES, 0, 3), hold(RES, 3 * RES, 13, 3)])).touches:
            self.assertEqual(x.fingers[0], LITTLE if x.held else THUMB)
        # With a beat further out as well it has to be a finger between the two.
        p = perform(chart([Note('TAP', RES + BEAT, 7, 3), Note('TAP', RES + 2 * BEAT, 13, 3)], [hold(RES, 2 * RES, 1, 3), hold(RES, 2 * RES, 10, 3)]))
        held = next(x for x in p.touches if x.held and x.hand == 1)
        out = next(x for x in p.touches if x.cell == 13)
        self.assertEqual(out.hand, 1); self.assertGreater(out.fingers[0], held.fingers[0])
        # A key on top of a wide one is not inside it.
        p = perform(chart([Note('TAP', RES + BEAT * k, 9, 3) for k in range(1, 4)], [hold(RES, 2 * RES, 6, 10), hold(RES, 2 * RES, 0, 3)]))
        self.assertTrue(all(x.fingers[0] != THUMB for x in p.touches if not x.held))

    def test_a_run_of_flicks_in_one_place_is_rubbed_by_one_hand(self):
        rub = lambda *cells, step=16, kind='FLK', width=6: taps(step, *cells, width=width, kind=kind)   # 0.083 s
        for cell in (0, 5, 10):
            with self.subTest(cell=cell): self.assertEqual(len(set(self.hands(chart(rub(*[cell] * 14))))), 1)
        self.assertEqual(len(set(self.hands(chart(rub(*[5] * 12, step=8, kind='TAP'))))), 1)   # keys as fast as that as well
        self.assertEqual(len(set(self.hands(chart(rub(*[4] * 12, step=12, kind='TAP', width=8))))), 1)   # wide ones a little slower too
        # The other hand does its own things meanwhile.
        c = chart(rub(*[0] * 16) + [Note('TAP', RES + 32 * k, 11 + k % 2, 3) for k in range(8)])
        self.assertEqual({(x.kind, x.hand) for x in perform(c).touches}, {('FLK', 0), ('TAP', 1)})
        # One that drifts over the field changes hands once, if at all.
        hands = self.hands(chart(rub(*[round(k * 10 / 23) for k in range(24)])))
        self.assertLessEqual(sum(a != b for a, b in zip(hands, hands[1:])), 1)
        # Two that run side by side in turn, 0.03 s apart: one for each hand.
        low = [k if k < 9 else 16 - k for k in range(17)]
        c = chart([Note('CHR', RES + 12 * k + 6 * j, a + 4 * (1 - j), 4) for k, a in enumerate(low) for j in (0, 1)])
        self.assertEqual(self.hands(c), 'RL' * 17)
        # AIR lines that start on the flicks are for the hand that does not rub: it goes up, and stays there from one to the next.
        air = lambda t: Line('TAP', [(t, 5, 6, 5.0, False), (t + 24, 5, 6, 5.0, True)])
        for every in (1, 2):
            p = perform(chart(rub(*[5] * 16), lines=[air(RES + 16 * k) for k in range(0, 16, every)]))
            with self.subTest(every=every):
                self.assertEqual(len({x.hand for x in p.touches[1:]}), 1)
                self.assertEqual({side for t, side in p.lifts}, {1 - p.touches[-1].hand})
        # Slower ones are struck, by the hands in turn or not: no motion.
        self.assertEqual(fingers.motions(chart(rub(*[5] * 8, step=48)))[0], {})

    def test_keys_that_two_hands_can_strike_are_not_rubbed(self):
        # 0.0625 s: narrow ones, or six keys wide, go to the hands in turn; to one alone where the other is busy.
        for cell, width in ((7, 2), (5, 6)):
            hands = self.hands(chart(taps(12, *[cell] * 12, width=width)))
            with self.subTest(width=width): self.assertIn(hands, ('LR' * 6, 'RL' * 6))
        c = chart(taps(12, *[7] * 12, width=2), [hold(RES - BEAT, 2 * RES, 0, 2)] + [hold(RES + 48 * k, RES + 48 * k + 36, 3, 2) for k in range(3)])
        self.assertEqual(self.hands(c), 'R' * 12)
        # Wide ones that go over the field and back too.
        self.assertIn(self.hands(chart(taps(12, *(8, 5, 3, 0, 3, 5) * 2, width=8))), ('LR' * 6, 'RL' * 6))
        # Wide and narrow in turn, moving on: a hand each.
        hands = self.hands(chart([Note('TAP', RES + 12 * k, (0, 3, 5, 8)[k // 4], (8, 4)[k % 2]) for k in range(16)]))
        self.assertLessEqual(sum(a == b for a, b in zip(hands, hands[1:])), 3)

    def test_a_sweep_that_starts_again_is_not_the_same_hand_s(self):
        # Four wide keys to the right, 0.031 s apart, and again from the left: no hand is back there in no time.
        got = self.hands(chart(taps(6, *(0, 3, 5, 8) * 3, width=8, kind='CHR')))
        for k in (4, 8): self.assertNotEqual(got[k - 1], got[k], got)

    def test_a_swipe_of_flicks_is_one_hand_s(self):
        # A key, a flick beside it, a long note beside that, 0.016 s apart; one is held at the other side or not.
        def swipe(t, *cells): return [Note('CHR', t, cells[0], 3), Note('FLK', t + 3, cells[1], 3)], hold(t + 6, t + 48, cells[2], 2)
        for cells, hand in (((13, 12, 11), 1), ((3, 4, 5), 0), ((8, 9, 10), 1), ((5, 4, 3), 0)):
            for other in ((), [hold(RES - BEAT, 2 * RES, 0 if hand else 13, 3)]):
                notes, end = swipe(RES, *cells)
                with self.subTest(cells=cells, other=bool(other)): self.assertEqual([x.hand for x in perform(chart(notes, [end, *other])).touches if x.tick >= RES], [hand] * 3)
        # Off the end of a slide, on and on: the hands do not go in between each other.
        notes, longs, left = [], [], True
        for k in range(6):
            t, a = RES + 90 * k, 0 if left else 13
            longs.append(slide((t, a + (3 if left else -3), 3), (t + 84, 7 if left else 6, 3)))
            notes += [Note('FLK', t + 87, 9 if left else 4, 3)]
            left = not left
        got = {x.tick: x.hand for x in perform(chart(notes, longs)).touches}
        self.assertEqual([got[l.tick] == got[n.tick] for l, n in zip(longs, notes)], [True] * 6)
        # Each goes on from the one just before, though a key of the other hand's lies in line with it.
        notes = [Note('CHR', RES, 0, 5), Note('CHR', RES, 8, 4, air='AUR'), Note('CHR', RES, 12, 4, air='AUR'), Note('FLK', RES + 3, 3, 5), Note('FLK', RES + 6, 5, 6)]
        self.assertEqual(self.hands(chart(notes), ('FLK',)), 'LL')
        # The hand that goes up touches the flicks on its way.
        c = chart([Note('CHR', RES, 8, 3, air='AUL'), Note('FLK', RES + 3, 5, 3), Note('FLK', RES + 6, 2, 3)])
        p = perform(c)
        self.assertEqual((self.hands(c), p.broken), ('LLL', []))
        # A flick thrown over to a short long note further on, and back; the other hand keeps its own at the side.
        c = chart([Note('FLK', RES + 48 * k - 3, 7 if k % 2 else 0, 3) for k in range(1, 6)], [hold(RES - BEAT, 2 * RES, 13, 3)] + [hold(RES + 48 * k, RES + 48 * k + 45, 0 if k % 2 else 7, 3) for k in range(6)])
        self.assertEqual({x.hand for x in perform(c).touches if x.cell < 13}, {0})

    def test_narrow_keys_in_a_quick_run_are_dragged_over(self):
        for cells in (range(4, 16, 2), range(10, -1, -2)):
            c = chart(taps(4, *cells, width=2, start=2 * RES))   # 0.021 s from key to key
            got = perform(c).touches
            with self.subTest(cells=cells):
                self.assertEqual(len({x.hand for x in got}), 1)
                self.assertEqual(len({x.fingers for x in got}), 1)   # and with one finger
        self.assertEqual(len(set(self.hands(chart(taps(8, 12, 8, 4, 0, width=4, kind='FLK'))))), 1)   # a sweep of flicks
        self.assertEqual({k[0] for k in fingers.motions(chart(taps(8, 12, 8, 4, 0, width=4)))[0].values()}, {'roll'})   # wide keys are rolled

    def test_down_and_up_beside_it_is_a_circle_of_one_hand(self):
        def circles(a, b, width, longs=()):
            return chart([n for k in range(4) for n in (Note('CHR', RES + BEAT * k, a, width, air='ADW'), Note('FLK', RES + BEAT * k, b, width, air='AUR'))], longs)
        for a, b, hand in ((8, 12, 1), (12, 8, 1), (0, 4, 0), (4, 0, 0)):
            with self.subTest(keys=(a, b)):
                self.assertEqual(self.hands(circles(a, b, 4)), 'LR'[hand] * 8)
                self.assertEqual(self.hands(circles(a, b, 4, [hold(RES - BEAT, 3 * RES, 0 if hand else 13, 3)])), 'LR'[hand] * 8)
        for x in perform(circles(0, 8, 8)).touches: self.assertEqual(x.hand, int(x.cell == 8))   # over the whole field: a hand each

    def test_a_trill_at_one_side_while_the_other_hand_is_away(self):
        trill = taps(BEAT // 4, *(0, 4) * 8, width=4)
        self.assertEqual(self.hands(chart(trill))[:4], 'LRLR')
        c = chart(trill + [Note('CHR', RES + BEAT * k, 12, 4) for k in range(4)])
        self.assertEqual({(x.kind, x.hand) for x in perform(c).touches}, {('TAP', 0), ('CHR', 1)})

    def test_slides_that_pass_each_other_change_hands(self):
        # They lie over each other in the middle: there each hand goes on with the other's, back to its own side.
        cross = [slide((RES, 1, 3), (RES + 2 * BEAT, 11, 3), (4 * RES, 11, 3)), slide((RES, 12, 3), (RES + 2 * BEAT, 2, 3), (4 * RES, 2, 3))]
        p = perform(chart([Note('TAP', 2 * RES + BEAT * k, (6, 8)[k % 2], 2) for k in range(6)], cross))
        self.assertEqual([[h[1] for h in x.held] for x in p.touches if x.held], [[0, 1], [1, 0]])
        for x in p.touches:
            if x.held: self.assertAlmostEqual(x.held[1][0], RES + BEAT, delta=24)
            else: self.assertEqual((x.hand, x.crossed), (int(x.cell == 8), False))
        # Over the whole field both of them, then each on the side the other one came from.
        wide = [slide((RES, a, 3), (RES + 2 * BEAT, 0, 16), (RES + 2 * BEAT + 12, 13 - a, 3), (3 * RES, 13 - a, 3)) for a in (0, 13)]
        self.assertEqual([[h[1] for h in x.held] for x in perform(chart([], wide)).touches], [[0, 1], [1, 0]])
        # Side by side they stay as they are.
        c = chart([], [slide((RES, 3, 4), (2 * RES, 5, 4), (3 * RES, 3, 4)), slide((RES, 8, 4), (2 * RES, 8, 4), (3 * RES, 9, 4))])
        self.assertEqual([len(x.held) for x in perform(c).touches], [1, 1])

    def test_a_slide_goes_over_where_the_other_hand_lands_on_it(self):
        # A slide from side to side; while it is at the left three keys come on the right, and one where it passes before.
        way = (8, 10, 11, 11, 9, 4, 1, 0, 2, 6, 9, 11)
        cells = ((0, 5), (4, 5), (0, 5), (4, 8), (11, 5), (7, 5), (11, 5))
        c = chart([Note('CHR' if w == 8 else 'TAP', RES + 36 * (9 + k), a, w) for k, (a, w) in enumerate(cells)], [slide(*((RES + 72 * k, a, 5) for k, a in enumerate(way)))])
        p = perform(c)
        self.assertEqual(self.hands(c, ('TAP',)), 'LLLRRR')
        self.assertFalse(any(x.crossed for x in p.touches))
        self.assertEqual([h[1] for x in p.touches for h in x.held][:2], [1, 0])

    def test_a_long_note_that_ends_far_from_the_next_strike(self):
        # Slides that sweep over the field, each begun where the last one ends far away: the hands take turns.
        for way, first in (((3, 12), 0), ((12, 3), 1)):
            c = chart([], [slide((RES + 48 * k, way[0], 4), (RES + 48 * (k + 1), way[1], 4)) for k in range(6)])
            hands = [x.hand for x in perform(c).touches]
            with self.subTest(way=way): self.assertIn(hands, ([0, 1] * 3, [1, 0] * 3))
        # The next finger takes one beside it, and one at the other side of a key the hand holds.
        c = chart([], [hold(RES, 3 * RES, 0, 3), hold(RES, RES + BEAT, 9, 3), hold(RES + BEAT, 2 * RES, 12, 3)])
        self.assertEqual([x.hand for x in perform(c).touches], [0, 1, 1])
        self.assertEqual((fingers.leap(9, 12, 12, 15), fingers.leap(0, 16, 1, 5), fingers.leap(0, 8, 8, 16)), (3, 0, 5 + 1))
        # But not while the other hand is free: two slides from the left, the first one's end goes up, the next one begins at the right.
        c = chart([Note('FLK', RES, 12, 4)], [slide((RES, 0, 3), (RES + 2 * BEAT, 1, 3), air='AIR'), slide((RES, 3, 4), (3 * RES, 8, 4)), slide((RES + 2 * BEAT, 8, 3), (2 * RES, 9, 3))])
        self.assertEqual({x.cell: x.hand for x in perform(c).touches if x.held}[8], 1)

    def test_a_free_hand_strikes_beside_what_the_other_one_holds(self):
        # The right hand holds two at the edge; a wide key now and then lies over the inner one and beyond it.
        c = chart(taps(BEAT // 2, 0, 0, 5, 7, 7, width=5), [hold(RES, 3 * RES, 8, 4), hold(RES, 3 * RES, 12, 4)])
        self.assertEqual(self.hands(c), 'LLLLL')
        # The hand that holds pays more for it when the other one has been doing nothing.
        k, s, st = fingers.Comfort(c), c.seconds(2 * RES), (7, 12, '', None, 'TAP', False)
        def cost(ago): return k.strike(1, [st], (0, 1), ((3.0, ((s - ago, (0, 5), False, ((0, 5),)),), -9.0, -9.0, (), -9.0, None), (13.0, (), -9.0, -9.0, (0, 1), -9.0, None)), ([], [st]), 2 * RES, s)
        self.assertGreater(cost(1.0), cost(0.09))

    def test_thumbs_strike_between_the_notes_held_at_the_edges(self):
        c = chart(taps(24, *[4, 10] * 8, start=RES + BEAT), [hold(RES, 3 * RES, 0, 3), hold(RES, 3 * RES, 13, 3)])
        p = perform(c)
        self.assertEqual({x.fingers for x in p.touches if not x.held}, {(fingers.THUMB,)})
        # Pairs there are a thumb each, not a hand's by turns.
        pairs = [Note('TAP', RES + BEAT + 28 * k, a, 3) for k in range(8) for a in (5, 9)]
        p = perform(chart(pairs, [hold(RES, 3 * RES, 0, 4), hold(RES, 3 * RES, 12, 4)]))
        self.assertEqual({(x.cell, x.hand, x.fingers) for x in p.touches if not x.held}, {(5, 0, (fingers.THUMB,)), (9, 1, (fingers.THUMB,))})

    def test_a_long_note_stays_where_it_is(self):
        # It swings to and fro over the middle, or shakes: neither the other hand nor another finger takes it over.
        for way in ((4, 10) * 6, (6, 7) * 12, (2, 5, 9, 12) * 3):
            c = chart([], [slide(*[(RES + 48 * k, a, 3) for k, a in enumerate(way)])])
            with self.subTest(way=way): self.assertEqual([len(x.held) for x in perform(c).touches], [1])
        # Two in one place are one: they go over at once and under one finger.
        c = chart(taps(BEAT // 2, *[12] * 6, start=RES + 3 * BEAT), [hold(RES, RES + BEAT, 2, 3)] + [slide((RES, 12, 3), (RES + BEAT, 12, 3), (RES + 2 * BEAT, 1, 3), (3 * RES, 1, 3)) for _ in range(2)])
        a, b = [x for x in perform(c).touches if x.kind == 'SLD']
        self.assertEqual(a.held, b.held)

    def test_the_keys_that_hold_a_slide(self):
        l = slide((RES, 4, 3), (RES + 8, 6, 3), (RES + 16, 4, 3), (2 * RES, 4, 3))
        c = chart([], [l])
        self.assertEqual(fingers.swept(l, RES + 8, c.seconds), (4, 9))
        self.assertEqual(fingers.swept(l, RES + BEAT * 2, c.seconds), (4, 7))
        self.assertEqual(fingers.swept(hold(RES, 2 * RES, 4, 3), RES + 12, c.seconds), (4, 7))

    def test_a_free_hand_helps(self):
        # Two keys at once are a hand each, though one could reach both; the free one goes up for the AIR beside the other's long note.
        c = chart([Note('TAP', RES + BEAT * k, a, 3) for k in range(6) for a in (1, 6)])
        self.assertEqual(self.hands(c), 'LR' * 6)
        c = chart([Note('CHR', RES + BEAT * k, 7, 3, air='AIR') for k in range(1, 4)], [hold(RES, 3 * RES, 12, 3)])
        self.assertEqual(self.hands(c), 'LLL')

    def test_pairs_with_a_key_in_common_are_a_hand_each(self):
        # 0.104 s: one hand stays on the middle key, the other one goes round.
        way = (9, 11, 12, 12, 11, 9)
        c = chart([Note('CHR', RES + 20 * k, a, w) for k, r in enumerate(way * 2) for a, w in ((6, 2), (r, 4))])
        self.assertEqual(self.hands(c), 'LR' * 12)
        self.assertEqual(self.hands(mirror(c)), 'LR' * 12)

    def test_long_notes_that_part_are_a_hand_each(self):
        c = chart([Note('CHR', RES, 7, 2)], [slide((RES, 7, 2), (RES + 48, b, 2)) for b in (3, 11)])
        self.assertEqual(sorted(x.hand for x in perform(c).touches if x.held), [0, 1])
        # Side by side one hand keeps them, for the other to strike.
        c = chart(taps(BEAT // 2, *[12] * 7, start=RES + BEAT // 2), [slide((RES, a, 3), (RES + 2 * BEAT, a + 3, 3)) for a in (0, 4)])
        self.assertEqual({x.hand for x in perform(c).touches if x.held}, {0})

    def test_a_second_search_goes_on_from_the_first(self):
        c = some(5)
        path = []
        first = fingers.Comfort(c)
        play(c, 12, comfort=first, path=path)
        late = path[-6][0]
        ways = []
        for saved in (None, first.saved):
            way = []
            again = fingers.Comfort(c, [(late, late + BEAT)], saved=saved)
            ways.append((play(c, 12, comfort=again, path=way), [p[:2] for p in way], [p[3] for p in way]))
            self.assertEqual(len(again.saved) < len(first.saved), saved is not None)
        self.assertEqual(ways[0], ways[1])

    def test_a_doublet_is_one_hand_s(self):
        c = chart([Note('TAP', RES + BEAT * k + 24 * j, (3, 8)[k % 2], 3) for k in range(6) for j in (0, 1)])   # 0.125 s
        self.assertEqual(self.hands(c), 'LLRR' * 3)

    def test_a_wide_key_further_on_is_another_place(self):
        self.assertTrue(fingers.same(0, 6, 1, 7))
        self.assertFalse(fingers.same(0, 6, 2, 8))
        self.assertTrue(fingers.same(0, 6, 2, 8, near=99))
        self.assertEqual(self.hands(chart(taps(24, 3, 5, 7, 9, width=4))), 'LLRR')
        self.assertEqual(self.hands(chart(taps(24, 9, 7, 5, 3, width=4))), 'RRLL')

    def test_off_the_end_of_a_long_note(self):
        # The hand is where the slide has taken it: the keys back from there are its own at first, a sweep of flicks to the end.
        for kind, hands in (('TAP', 'RRLL'), ('FLK', 'RRRR')):
            c = chart(taps(12, 10, 7, 4, 1, start=2 * RES + 12, kind=kind), [hold(RES, 2 * RES, 0, 2), slide((RES, 2, 3), (2 * RES, 13, 3))])
            self.assertEqual(self.hands(c), hands)
        self.assertGreater(fingers.off(8, 0.0), fingers.off(8, 0.1))   # and no leap at once
        self.assertEqual((fingers.off(3, 0.0), fingers.off(8, 0.2)), (0, 0))

    def test_across_the_other_hand(self):
        # The left hand holds, so it cannot go up for the AIR at the left end: the right hand jumps over it.
        c = chart(taps(BEAT // 2, 11, 11, 11, 0, 11, 11, 11), [hold(RES - BEAT, 2 * RES, 7, 3)])
        c.notes[3].air = 'AUR'
        got = [x for x in perform(c).touches if x.kind == 'TAP']
        self.assertEqual([(x.hand, x.crossed) for x in got], [(1, False)] * 3 + [(1, True)] + [(1, False)] * 3)
        # One key of overlap is not across; hands that run on side by side are not either.
        self.assertFalse(fingers.beyond(0, (6, 10), (5, 9)))
        self.assertTrue(fingers.beyond(0, (9, 12), (5, 9)) and fingers.beyond(1, (2, 5), (5, 9)))

    def test_a_wide_key_is_either_hand_s(self):
        free, = [x for x in perform(chart([Note('TAP', RES, 0, 16)])).touches]
        self.assertTrue(free.both); self.assertGreater(len(free.fingers), 1)
        tap = [x for x in perform(chart([Note('TAP', RES + BEAT, 3, 8)], [hold(RES, 2 * RES, 0, 3)])).touches if x.kind == 'TAP']
        self.assertFalse(tap[0].both)

    def test_airs(self):
        c = chart([Note('TAP', RES + k * BEAT, 2 + 8 * (k % 2), 4, air='AIR') for k in range(6)])
        p = perform(c)
        self.assertEqual(self.hands(c), 'LR' * 3)
        self.assertEqual(p.lifts, [(x.tick, x.hand) for x in p.touches])
        line = Line('TAP', [(RES, 2, 4, 5.0, False), (2 * RES, 2, 4, 5.0, True)])   # one hand stays up, the other plays
        c = chart(taps(BEAT, 2, 5, 5, 5), lines=[line])
        self.assertEqual(self.hands(c), 'LRRR')
        self.assertEqual(perform(c).lifts, [(RES, 0)])
        for held, cell in ((0, 2), (1, 12)):   # the hand that holds a long note stays down: the other one goes up
            c = chart([Note('TAP', RES + BEAT, 7, 3)], [hold(RES, 2 * RES, cell, 3)], [Line('TAP', [(RES + BEAT, 7, 3, 5.0, False), (2 * RES, 7, 3, 5.0, True)])])
            p = perform(c)
            self.assertEqual([x.held[0][1] for x in p.touches if x.held], [held])
            self.assertEqual(p.lifts, [(RES + BEAT, 1 - held)])
        c = chart([Note('TAP', RES, 2, 3)], [hold(RES, RES + BEAT, 11, 3)], [Line('HLD', [(RES + BEAT, 11, 3, 5.0, False), (2 * RES, 11, 3, 5.0, True)])])   # off the end of one
        self.assertEqual(perform(c).lifts, [(RES + BEAT, 1)])

    def test_staggered_releases_use_both_hands(self):
        for first, second in ((9, 0), (0, 9)):
            with self.subTest(first=first), tempfile.TemporaryDirectory() as d:
                s = Score(bpm=220)
                s.chain((1, first, 3), (1.25, first, 3), flick=True)
                s.chain((1, second, 3), (1.28125, second, 3), flick=True)
                path = Path(d) / 'score.json'
                path.write_text(json.dumps(s.json()))
                e = Edit(draft(load_pjsk(path))[0])
                e.line(1.25, first * 4 // 3, 2)
                e.line(1.28125, second * 4 // 3, 2)
                self.assertEqual(perform(e.c).lifts, [(480, int(first > 0)), (492, int(second > 0))])

    def test_mirrored(self):
        for c in (chart(taps(BEAT // 4, 1, 4, 9, 12, 9, 5, 2)), chart(taps(BEAT // 4, *(9, 13) * 4, start=RES + BEAT), [hold(RES, 3 * RES, 1, 3)])):
            a, b = perform(c).touches, perform(mirror(c)).touches
            pick = lambda T, flip: sorted((x.tick, 16 - x.cell - x.width if flip else x.cell, x.hand ^ flip, x.fingers) for x in T)
            self.assertEqual(pick(a, 0), pick(b, 1))

    def test_no_limit_is_broken_for_comfort(self):
        for seed in range(12):
            c = some(seed)
            with self.subTest(seed=seed): self.assertLessEqual(len(perform(c).broken), len(play(c)[0]))
        c = some(3)
        self.assertEqual(play(c), play(c, path=[]))

    def test_when_the_nice_ways_all_break(self):
        c = some(1)
        real = fingers.play
        def fails(chart, beam=24, trace=None, comfort=None, path=None):
            broken, tight = real(chart, comfort=comfort, path=path)
            return (broken + [(RES, 'made up')] * 99 if comfort else broken), tight
        with mock.patch.object(fingers, 'play', fails): p = perform(c)
        self.assertEqual(p.broken, play(c)[0])
        self.assertEqual(len(p.touches), len(c.notes) + len(c.longs))

    def test_fingers_lie_as_the_keys_do(self):
        for seed in range(8):
            c = some(seed)
            at = {}
            for x in perform(c).touches:
                self.assertTrue(x.fingers and all(THUMB <= f <= LITTLE for f in x.fingers) and len(set(x.fingers)) == len(x.fingers))
                at.setdefault((x.tick, x.hand), []).append(x)
            for (t, hand), T in at.items():
                for x in T:
                    for y in T:
                        if x.cell + x.width <= y.cell and len(T) <= 5:   # x lies left of y
                            self.assertTrue(x.fingers[0] < y.fingers[0] if hand else x.fingers[0] > y.fingers[0], (seed, t, T))

    def test_the_demo_and_the_command_line(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'score.json'
            path.write_text(json.dumps(demo()))
            c, _ = draft(load_pjsk(path))
            save_c2s(c, Path(folder) / 'demo.c2s')
            p = perform(c)
            self.assertEqual(p.broken, [])
            self.assertEqual(len(p.touches), len(c.notes) + len([l for l in c.longs if l.kind != 'GUIDE']))
            self.assertEqual([(x.tick, x.cell) for x in p.touches], sorted((x.tick, x.cell) for x in p.touches))
            for more, words in ((['--from', '1', '--to', '2'], ('1.000', 'L', 'R', 'CHR')), (['--stats'], ('notes', 'crossed', 'one-hand trills'))):
                out = io.StringIO()
                with mock.patch.object(sys, 'argv', ['fingers.py', str(Path(folder) / 'demo.c2s'), *more]), contextlib.redirect_stdout(out): fingers.main()
                for w in words: self.assertIn(w, out.getvalue())
            s = Score(bpm=120)   # a PJSK trill of the two hands, drafted
            for k in range(8): s.tap(1 + k / 16, 2 if k % 2 == 0 else 8, 2)
            path.write_text(json.dumps(s.json()))
            self.assertEqual(''.join('LR'[x.hand] for x in perform(draft(load_pjsk(path))[0]).touches), 'LR' * 4)


if __name__ == '__main__': unittest.main()
