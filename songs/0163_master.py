"""the EmpErroR MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides: taps, flicks, holds and slides that the draft maps one to
# one, and two hands play all of it as it is (the 1/16 trills in the middle at 5, 48, 61-62, 91-92 and
# 120-123 alternate between the hands; the crossing slides at 53-55 are crossed arms, as in PJSK).
# 34: the right slide snaps out to 8-16 at each of the left hand's flicks and glides back to 12-16: a
# movement on the beat (every 1/4), not a shake; it stays.
# 35-35.6: the left slide's inner edge flaps out from 0-4 to 0-9 and back every 1/16: an effect, kept.

# 9, 11, 28, 29, 36 and 37: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((9.125, 12, 12), (11.125, 12, 12), (28.625, 8, 12), (29.375, 8, 12), (36.625, 0, 0),
                (37.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 13: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(13.125, 12, 13.5, 12)
# 81-93: hold both flicks up to the next chord.
for m in (81, 85, 89, 93):
    e.line(m, 0, m+0.375, 0)
    e.line(m, 12, m+0.375, 12)
# 97-101: alternate the flicks, starting on the left. Leave the ground
# notes to the opposite hand.
for m, x, y in ((97, 0, 0), (97.75, 12, 12), (98, 0, 0), (98.75, 12, 12), (99, 0, 0), (99.75, 12, 8),
                (100, 0, 4), (101, 12, 12)):
    e.line(m, x, m+0.25, y)
# 101 and 102: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((101.75, 0), (102, 12)):
    e.line(m, x, m+0.25, x)
# 118: both hands rise on the chord. Land the left on the hold and let
# the right finish in the air.
e.line(118.75, 0, 119, 4)
e.line(118.75, 13, 119)
save(e, 163, 36)
