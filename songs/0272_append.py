"""ジェヘナ APPEND"""
from song import *
e = start()


def swiped(a, b):
    """FLKs in measures [a, b) that a hand swipes on into the head of a long note 0.065 s or less
    after, on or next to the FLK's keys: the swipe reaches the head's keys early, so the head is an
    ExTAP; and the FLK points the way the hand goes (the draft's points by the side it is on)."""
    count = 0
    for f in [n for n in e.c.notes if n.kind == 'FLK' and e.t(a) <= n.tick < e.t(b)]:
        for l in e.c.longs:
            cell, w = l.points[0][1:3]
            if 0 < e.c.seconds(l.tick) - e.c.seconds(f.tick) <= 0.065 and cell - 1 <= f.cell + f.width and f.cell <= cell + w + 1:
                l.ex = True
                f.flick = 'R' if cell + w / 2 > f.cell + f.width / 2 else 'L'
                count += 1
    return count


# 2-2.9, 4-4.8: each short hold comes 1/48 after a trace on the side it is swiped in from (from the key
# struck just before, or the hold just let go of). The trace stays a FLK and points the way the hand
# goes (right as often as left); the hold it swipes into is an ExTAP.
assert swiped(2, 8) == 15
# 4.875-4.9167: both hands swipe left over three traces each, 1/48 apart: the right hand's go left too.
for m, key in ((4.875, 13), (4.8958, 10), (4.9167, 8)): e.note(m, key).flick = 'L'
# 33, 34, 55, 56: a key, then two traces 1/64 apart swiping on to a short hold (the other hand's hold
# kept on the far side): FLKs, as above.
assert swiped(33, 35) + swiped(55, 57) == 16
# 45.875: three two-lane traces go left at 78 ms a step
# while the opposite hand holds. Swipe through all three.
for m, key in ((45.875, 14), (45+11/12, 11), (45+23/24, 9)):
    e.flick(m, key, 'L')
# 72-79: the same swipes on to short holds every 1/4, while the other hand holds or strikes its side.
assert swiped(72, 80) == 16
# 16.5: the two hold ends flicked up 0.23 s before the taps flicked up on the same hands: the draft
# keeps only the later AIR of each hand (AIRs of one hand at least 0.25 s apart).
# 29, 29.5, 31, 31.5, 51, 53, 59.75: two curved slides started together in one half and flicked up at
# their ends: one hand spreads over both, the other strikes its own side (PJSK's own).
# 37.75: four short holds over the field, two in each half: each hand spreads over two.

# 13, 15 and 16: hold both lifts up to the next chord.
for m, x, y in ((13.25, 0, 4), (13.25, 12, 12), (13.75, 4, 0), (13.75, 8, 8), (15.25, 4, 0),
                (15.25, 8, 8), (15.75, 0, 4), (15.75, 12, 12), (16.625, 0, 0), (16.625, 8, 12)):
    e.line(m, x, m+0.125, y)
# 14: both hands rise on the chord. Land the left on the hold and let
# the right finish in the air.
e.line(14.5, 0, 14.625, 4)
e.line(14.5, 8, 14.625)
# 39: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(39+5/24, 5, 39.625, 0)
e.line(39+5/24, 13, 39.625)
# 72, 74 and 76: alternate the hold releases over the rests, starting
# on the left.
for m, x, y in ((72.875, 0, 0), (74.875, 12, 11), (76.875, 0, 0)):
    e.line(m, x, m+0.125, y)
save(e, 272, 31)
