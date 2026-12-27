"""Wonder Style MASTER"""
from song import *
e = start()
# 28.75: the swing of three strips ends in a double lift with a beat of
# rest before the next part. Both hands stay up and come down on its
# opening pair. (12.75 looks the same but has a tap in that rest.)
e.line(28.75, 1, 29, 1)
e.line(28.75, 13, 29, 13)
# 37-40: one hand goes up twice a bar and has nothing else, the other
# one plays small keys and a narrow strip. From the first lift of each
# bar that hand stays up until the second one.
for m, x in ((37.25, 13), (38.25, 9), (39.25, 1), (40.25, 5)):
    e.line(m, x, m+.5, x)

# 7: open out from the paired slide releases to the next chord.
e.line(7, 4, 7.25, 0)
e.line(7, 8, 7.25, 12)
# 38, 62 and 63: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((38.75, 8, 13), (62.25, 0, 4), (63.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 42: keep the left hand up from the slide release to the next tap
# while the right takes the two taps.
e.line(42.125, 0, 42.5, 0)
# 48 and 56: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((48.25, 12), (56.25, 0)):
    e.line(m, x, m+0.25, x)
# 60: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(60.25, 0, 12, 60.4375, 4)
# 61: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(61.25, 0, 61.5, 4)
# 61: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(61.75, 0, 62, 4)
save(e, 362, 28)
