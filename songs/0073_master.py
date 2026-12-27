"""ニア MASTER"""
from song import *
e = start()

# m41.25: The shifted chords still open with both hands.
e.air(41.25, 5, 'AUR')
e.air(41.625, 3, 'AUL')
e.air(42.125, 12, 'AUR')
e.air(42.25, 5, 'AUR')
e.air(42.375, 12, 'AUR')

# m43: carry the lifts across the gap to the next keys.
e.line(43, 0, 43.25, 0)
e.line(43, 12, 43.25, 7)
e.line(44, 0, 44.25, 5)
e.line(44, 12, 44.25, 12)
e.line(47, 0, 47.25, 0)
e.line(47, 12, 47.25, 7)
e.line(48, 0, 48.25, 5)
e.line(48, 12, 48.25, 12)

# 7 and 15: carry the left-hand flicks to the next slides while the
# right hand takes the long notes.
for m in (7.875, 15.875):
    e.line(m, 0, m+0.375, 0)
# 18 and 20: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((18, 12, 9), (20, 0, 3)):
    e.line(m, x, m+0.25, y)
# 37: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((37, 12, 8), (37.25, 0, 4), (37.5, 12, 8), (37.75, 0, 4)):
    e.line(m, x, m+0.125, y)
# 38: carry the right flick straight up to the next slide.
e.line(38, 12, 38.25, 12)
# 51 and 53: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((51.375, 0), (53.375, 12)):
    e.line(m, x, m+0.125, x)
# 55 and 57: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((55.375, 12), (57.375, 0)):
    e.line(m, x, m+0.125, x)
save(e, 73, 27)
