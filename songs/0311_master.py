"""夜明けと蛍 MASTER"""
from song import *
e = start()

# m5.5: carry the lifts across the gap to the next keys.
e.line(5.5, 5, 5.625, 4)
e.kind(5.5, 12, 'CHR')
e.line(5.5, 12, 5.625, 12)
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 5.875, 5)
e.kind(5.75, 7, 'CHR')
e.line(5.75, 7, 5.875, 12)
e.kind(16.75, 0, 'CHR')
e.line(16.75, 0, 16.875, 5)
e.kind(16.75, 11, 'CHR')
e.line(16.75, 11, 16.875, 12)
e.line(19.75, 8, 19.875, 9)

# 11: open out from the paired flicks to the next chord.
e.line(11.5, 5, 11.75, 3)
e.line(11.5, 8, 11.75, 11)
# 17, 21, 37 and 43: alternate the flicks, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((17, 0, 0), (21, 12, 12), (37.875, 4, 0), (43.75, 12, 8)):
    e.line(m, x, m+0.125, y)
# 33: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(33.875, 12, 34, 12)
# 34 and 38: sustain the slide releases over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x in ((34.375, 0), (34.875, 12), (38.375, 12)):
    e.line(m, x, m+0.125, x)
# 37: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(37.125, 0, 37.25, 0)
# 37-45: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((37.75, 8, 12), (41, 0, 0), (41.25, 0, 0), (42.25, 0, 4), (42.75, 12, 12),
                (43.25, 0, 4), (45.75, 12, 8)):
    e.line(m, x, m+0.125, y)
save(e, 311, 26)
