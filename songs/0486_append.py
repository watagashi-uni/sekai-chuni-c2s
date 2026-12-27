"""おぎゃりないざー APPEND"""
from song import *
e = start()

# 1: each hand strikes a critical note at the edge and the head of the slide beside it at once, then
# follows the slide: it cannot lift, so the side flicks on the edge notes are ExTAPs alone (as at 3).
e.air(1, 1, ''); e.air(1, 14, '')
# 5, 33, 35, 37, 38: a critical note with a side flick that is the head of a slide without one. Drawn
# as both, it is a note struck on the slide's own head, and an AIR from a hand that holds on: the
# slide with an ExTAP head.
for m in (5, 33, 35, 37, 38):
    for l in [l for l in e.c.longs if l.tick == e.t(m)]:
        e.c.notes = [n for n in e.c.notes if not (n.tick == l.tick and (n.cell, n.width) == tuple(l.points[0][1:3]))]
        l.ex = True
# 8.25-9: four holds over the whole field that go on as slides shaking across half of it every 1/32.
# The draft cut them at 8.5 into four new heads; they are four HOLDs, two a hand, all lifted at 9.
for key in (1, 5, 9, 13): e.drop(8.25, key); e.drop(8.5, key)
for cell in (0, 4, 8, 12): e.hold(8.25, 9, cell, 4, air='AIR')
# Slides that shake a key or so every 1/64 to 1/32 (9.875, 11.875, 94-98.5, 120): effects, kept as PJSK draws them.
# 45.25-45.5: the same at the edges, released into a critical trace over the whole field that flicks
# up: both hands lift off the HOLDs. A FLK there would be rubbed while letting go.
e.long(45.25, 1).air = 'AUL'; e.long(45.25, 14).air = 'AUR'
e.cut(45.5, 8)
# 49.5-50.25: the two sides pulse under the palms and the middle pulses under the thumbs.
# Keep all three paths. The thumbs are already there, so give their head an ExTAP and lift together.
middle = e.long(50, 8)
middle.ex, middle.air = True, 'AIR'
# m51: three pairs of opposite, fast sweeps. Split each
# widening pair at the centre. The left and right hands strike
# separately, then rub outwards through both traces in 32 ms.
for i, (x, w) in enumerate(((5, 3), (4, 4), (3, 5))):
    m = 51 + 1/6 + i/4
    e.drop(m, 7)
    e.cut(m + 1/12, 8)
    for start, side in ((m, 'L'), (m + 1/12, 'R')):
        e.add('CHR', start, x if side == 'L' else 8, w)
        for j, distance in enumerate(((1, 2), (1, 3), (2, 3))[i], 1):
            cell = x - distance if side == 'L' else 8 + distance
            e.add('FLK', start + j/48, cell, w, flick=side)

# 56.5-57.25: the field in four critical notes that flick, a hand on each half. Thinning one hand's
# AIRs (0.25 s apart) left one of the two notes it strikes together with an AIR and not the other:
# both or neither. Left: 56.5, 56.875, 57.25; right: 56.75, 57.25.
for m, keys, air in ((56.5, (1, 5), 'AIR'), (56.5, (9, 13), ''), (56.875, (1, 5), 'AUL'), (57.125, (1, 5, 9, 13), '')):
    for key in keys: e.air(m, key, air)
# 73-73.5: a trace in the middle every 1/24 that never moves, a finger kept there: a HOLD (draft).
# 75-75.5: a note and two slides that start on it and shake ever wider out to each half: an effect, kept.
# 87.625: the left hand lets go of two slides with a flick and strikes again with one 0.235 s later:
# the AIR is the last one's (thinning had left it on one of the two slides).
e.long(87.625, 1, end=True).air = ''
# 92, 100: a hold over the whole field with a picture of 0.06 s flashes on it (kept), released with a
# flick up: both hands up.
for m in (92, 100): e.long(m, 8).air = 'AIR'
# 98.75-100: the two shaking slides at the edges go on under a run of 16 keys, 0.059 s apart, half of
# them 3 to 5 keys from what is held (MarbleBlue. 93): they are let go of when the run starts.
for key in (1, 14):
    l = e.long(98.75, key); l.points = [q for q in l.points if q[0] < e.t(99)] + [(e.t(99), *(round(v) for v in l.at(e.t(99))), True)]
# 109 (a slide over the whole field shaking, closing to the middle) and 111.5 (the middle one shaking
# between the critical notes, flicked up at its end): effects, kept.
e.long(111.5, 8).air = 'AIR'
# m108-109: two real half-width presses enter the skip.
# Their ends are unjudged. The full-width trace starts the
# closing zigzag under the same hands. Carry the left hand
# into it and let the right go, with no fresh attack.
l = e.long(108, 3)
tail = e.long(109, 7)
l.kind = 'SLD'
l.points[-1] = (tail.tick-1, 0, 8, False)
l.points.extend(tail.points)
e.c.longs.remove(tail)
# 59-60: swipe from each edge tap towards the opposite side before
# the next chord. At 71 the two narrow stairs both travel left.
for m in (59.625, 60.375, 71, 71.25): e.swipe(m, 14, 'L', head='TAP')
for m in (60, 60.75): e.swipe(m, 1, 'R', head='TAP')

# 4.5: the two centre taps lead right and back, then left and back.
# The last flick ends just before both hands open on the gold heads.
e.swipe(4.5, 7, 'RRRLL', head='TAP')
e.swipe(4.75, 7, 'LLLRR', head='TAP')
# 82: flick left between the four-part holds and back right on the
# other side. Protect both incoming heads under the moving hand.
e.swipe(82.28125, 10, 'L')
e.swipe(82.78125, 2, 'R')
for x in (1, 5): e.long(82.5, x).ex = True

# 69: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(69.5, 4, 69.75, 0)
e.line(69.5, 8, 69.75)
# 76, 78 and 84: bring each raised hand back on its next tap after the
# gap.
for m, x in ((76.25, 12), (78.25, 0), (84.25, 0)):
    e.line(m, x, m+0.25, x)
# 122: open out from the paired flicks to the next chord.
e.line(122.25, 4, 122.5, 0)
e.line(122.25, 8, 122.5, 12)

# 39: the moving traces run from right to left, turn at the far edge
# and come back once more. Keep all three independent gold beats.
e.flicks(39, 1/16, 'LLLLLRRRRLLL')

# 82.5: the seven leftward traces brush the third of four holds.
# Protect it as well as the two trace starts. Keep the far right
# hold independent and preserve all four release times.
e.long(82.5, 8).ex = True
save(e, 486, 37)
