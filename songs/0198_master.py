"""グッバイ宣言 MASTER"""
from song import *

e = start()
# m15-16: keep the offset attacks with protected heads and
# the new strike at m16. The wide tremolos at m49-55 and
# the crossing double loops at m81 and m83 are intentional.

# 17 and 19: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((17.25, 0), (19.25, 11)):
    e.line(m, x, m+0.25, x)
# 17 and 19: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((17.75, 0), (19.75, 11)):
    e.line(m, x, m+0.25, x)
# 18 and 20: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x in ((18.25, 0), (18.75, 0), (20.25, 11)):
    e.line(m, x, m+0.25, x)
# 27 and 35: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((27, 8, 12), (27.5, 0, 0), (35, 0, 0), (35.5, 8, 12)):
    e.line(m, x, m+0.25, y)
# 49 and 83: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((49, 0, 0), (49, 13, 8), (83.875, 0, 0), (83.875, 12, 12)):
    e.line(m, x, m+0.25, y)
# 60: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(60.875, 12, 61.25, 12)
save(e, 198, 30)
