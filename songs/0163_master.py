"""the EmpErroR MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides: taps, flicks, holds and slides that the draft maps one to
# one, and two hands play all of it as it is (the 1/16 trills in the middle at 5, 48, 61-62, 91-92 and
# 120-123 alternate between the hands; the crossing slides at 53-55 are crossed arms, as in PJSK).
# 34: the right slide snaps out to 8-16 at each of the left hand's flicks and glides back to 12-16: a
# movement on the beat (every 1/4), not a shake; it stays.
# 35-35.6: the left slide's inner edge flaps out from 0-4 to 0-9 and back every 1/16, nothing else to
# play: an effect. Held still on 0-4 up to where it moves right (35.61); the move and the rest stay.
l = e.long(35, 1)
l.points = [l.points[0]] + [q for q in l.points if q[0] >= e.t(35.609375)]
save(e, 163, 36)
