"""ワンスアポンアドリーム MASTER"""
from song import *
e = start()
# 21.375 and 23.375: both shaking strips end in a lift, and a double
# flick follows 0.23 s later. The draft kept only the second.
for m, keys in ((21.375, (3, 11)), (23.375, (4, 10))):
    for x in keys:
        e.long(m, x, end=True).air = 'AIR'
# 26.375 to 27: the flick moves from the edge to the middle beside the
# hand that keeps striking its own side. The draft kept both lifts of
# the first pair and only one of its mirror image.
e.air(26.875, 11)

# 4, 28 and 29: a double lift with an empty beat after it. Up with both
# hands, down on the next pair.
for m, x, y in ((4, 0, 0), (4, 8, 7), (28, 0, 3), (28, 11, 9), (29, 0, 3), (29, 8, 8)):
    e.line(m, x, m+.25, y)

# 8 and 9: alternate the flicks over the rests, starting on the left.
for m, x, y in ((8.75, 0, 5), (9.75, 12, 13)):
    e.line(m, x, m+0.25, y)
# 24: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(24.5, 0, 24.75, 0)
# 36: alternate the slide releases, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((36, 8, 12), (36.5, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 45: hold both flicks up to the next chord.
e.line(45.75, 3, 45.9375, 0)
e.line(45.75, 11, 45.9375, 8)
save(e, 105, 28)
