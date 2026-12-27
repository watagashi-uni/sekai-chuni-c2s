"""マシンガンポエムドール MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides. The swinging slides (the S curves at 55-56.5, the zigzags
# with a note on each turn at 27-30) are moves a hand follows; the ones that flap or step every few ticks
# (14.625-15, 106.5-106.75, 112-112.5) are effects: all kept as PJSK draws them.
# 76.5: a full-width flick and another 1/8 later. The draft kept only the second (0.14 s apart), but they
# are two hands: the right one lifted at 76 and takes 76.5, the left one lifted at 76.25 and takes 76.625.
e.air(76.5, 8, 'AIR')
# 59.625-59.875 and 124.5-124.75: both sides flick up three times 1/8 apart: each hand keeps only its
# last AIR (draft).
# 92, 100: four wide flicks alternate sides with three taps inside each
# one, 68 ms apart. Keep every accent and lift only on the last of each
# group so the hands can alternate on the roll.
for m in (92, 100):
    for i in range(3): e.air(m + i / 4, 8, '')

# 18, 77 and 88: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((18.75, 0, 0), (18.75, 8, 7), (77.375, 0, 0), (77.375, 12, 12), (88.125, 0, 0),
                (88.125, 8, 12), (88.75, 0, 4), (88.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 42: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(42.5, 0, 42.75, 0)
# 66, 74 and 115: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((66.625, 12, 8), (74.625, 0, 4), (115, 4, 0)):
    e.line(m, x, m+0.25, y)
save(e, 176, 36)
