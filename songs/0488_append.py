"""メモリア APPEND"""
from song import *
e = start()
# 3-3.625, 107.75-109.25: the scroll stands still and then leaps. A line's end or a
# plate there hangs in one place and is at the hand at once: nothing to play in them
# 75-82: everything flashes by at 10000 times the speed: PJSK's own keys, nothing in the air
# 91, 107: both hands lift off the wide flick. Keep both halves clear.
for m in (91.25, 107.75): e.split(m, 1); e.air(m, 12, 'AUR')
# 127-132: all five releases are plain. Let the five gold
# guides converge on their own through the long empty ending.
# 26-28 (playtest 26.838): PJSK holds four slides that end one after another at 27, 27.25, 27.5
# and 27.75, while a long note with no head goes on from the first and widens over each end in
# turn. Written out, that widening slide begins with a head at 27 and each step to a new width
# shows as one more head: four new presses where PJSK presses nothing. The first slide goes on
# instead, with no head between: it widens over each end as PJSK's does (27.25, 27.5, 27.75) to
# 0-16, and flicks up at 28.
widening = e.long(27, 0)
e.c.longs.remove(widening)
first = e.long(27, 0, end=True)
first.points[-1] = (*first.points[-1][:3], True)
first.points += [(t, c, w, False) for t, c, w, _ in widening.points[1:-1]] + [(*widening.points[-1][:3], True)]
first.air = widening.air
# 86.5: a genuine gold tap starts the fan of traces. Separate
# the unjudged tip from that tap so the new strike is visible.
e.restrike(86.5, 7)

# 69-70: each outside tap moves two keys onto a trace head in
# 37 ms. Keep contact while the other hand flicks away.
for m, x, y, z in ((69.75, 9, 8, 7), (70.75, 1, 3, 4)):
    e.carry(m, x, (m+1/64, y, 5), (m+1/32, z, 5))
# 85.375: three keys of travel alongside the curve. Keep the
# two original trace beats as a short slide before the next hit.
e.carry(85.375, 1, (85.4375, 3, 2), (85.5, 4, 3))

# 20 and 28: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((20.875, 11, 13), (28.875, 0, 0)):
    e.line(m, x, m+0.25, y)
# 59: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(59.75, 0, 60)
e.line(59.75, 13, 60, 13)
save(e, 488, 37)
