"""MOTTO!!! APPEND"""
from song import *
e = start()
# 2-5: PJSK strikes pairs of critical taps on headless holds. 39-42: the same
# pattern one finger at a time, with taps between the two held fingers. 72-73:
# alternating critical taps start the outward curves. Give each strip one yellow
# head instead of a tap and a second head. At 73 the tap covers 5-16 of the
# strip's 4-16; keep the full arc where it meets the neighbouring slide.
for m, keys in ((2, (5, 13)), (2.5, (0, 8)), (3, (5, 13)), (4, (0, 9)),
                (4.5, (3, 12)), (5, (0, 9)), (39.25, (8,)), (39.5, (13,)),
                (41.25, (5,)), (41.5, (0,)), (72, (7,)), (72.25, (0,)),
                (72.5, (5,)), (72.75, (0,)), (73, (5,))):
    for key in keys:
        n = e.note(m, key, ('CHR',))
        l = e.long(m, key)
        assert not n.air and l.points[0][1:3] == ((4, 12) if m == 73 else (n.cell, n.width))
        e.c.notes.remove(n)
        l.ex = True
# 6-7.75: the full-width taps sit over a growing chord. Keep each hold and
# strike with spare fingers until all four lift together.
# 26.625: both outward flicks have guides to the middle pair at 27. Keep both
# AIR lines so the two hands come down together.
# 62-64.75: three swelling slides share a single start, then fan out into
# separate flicks. Keep all three paths and let one press start them together.

# 60.375 and 60.625: the right-hand gold hit leads left in
# both groups while the other hand lifts.
e.flow(60.375, 60.65)

# 25: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(25.5, 0, 25.75)
e.line(25.5, 8, 25.75, 8)

# 28 and 32: opposite gold hits four ticks from the ends of their
# guides. Each sweeps out from the inner edge. Reverse at 32.
for m, right in ((28.625, True), (28.75, False), (32.625, False), (32.75, True)):
    e.add('FLK', m + 1/96, 9 if right else 1, 6, flick='R' if right else 'L')

# 60.875: the right gold hit sweeps in to the continuous strip. Keep
# both left lifts on that beat.
e.lead_in(60.875, 11, 8, 5)
save(e, 405, 29)
