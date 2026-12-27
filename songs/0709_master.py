"""初音ミクの消失−劇場版− MASTER"""
from song import *
e = start()
# 23-25: the six little swipes from the middle go outwards. Keep
# both traces in each and the separate attacks on the other side.
# 90 and 98: the three eight-key accents overlap. Take the first
# run R-L-R (keys 10, 4, 7), then the mirror L-R-L (5, 11, 8).
# Even at 240 BPM one hand has 333 ms between its lifts.
e.air(90.5, 10)
e.air(98 + 2/3, 9)

# 102.5: swipe in from the right and then the left. Both actual
# hits stay gold, as does the taper reached just 42 ms later.
e.swipe(102.5, 12, 'L', head='CHR')
e.swipe(102.75, 2, 'R', head='CHR')
e.long(103, 7).ex = True

# 31: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(31, 12, 31.25, 8)
# 32: keep the left hand up from the hold release to the next tap while
# the right follows the long note.
e.line(32, 0, 32.25, 4)
# 36: carry the left flick inwards to the next tap.
e.line(36, 0, 36.25, 4)
# 42 and 63: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((42.75, 0, None), (42.75, 11, 8), (63.5, 0, None), (63.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 60, 61 and 62: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((60.5, 0, 4), (61.5, 8, 8), (62.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 68-74: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((68.75, 0, 3), (69.75, 0, 3), (70.75, 8, 8), (71.75, 8, 11), (72.75, 0, 3),
                (74.75, 0, 3)):
    e.line(m, x, m+0.25, y)
save(e, 709, 33)
