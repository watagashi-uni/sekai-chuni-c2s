"""どりーみんチュチュ MASTER"""
from song import *
e = start()
# 27, 31, 35, 39, 40 and 60: one hand goes up on every eighth, 0.23 s
# apart, while the other plays a short hold with each. The draft kept
# one lift in four or two. At 39 and 40 the hands change half way.
for m, keys in ((27, (9, 10, 12)), (31, (13, 12, 10)), (35, (5, 4, 2)), (60, (1, 2, 4))):
    for i, x in enumerate(keys):
        e.air(m+(i+1)/8, x)
for m, x in ((39.125, 1), (39.375, 12), (40.125, 13), (40.375, 2)):
    e.air(m, x)

# 15.75 and 50.5: both hands go up at the end of a phrase with
# nothing until the next pair.
e.line(15.75, 0, 16, 0)
e.line(15.75, 12, 16, 12)
e.line(50.5, 0, 50.875, 0)
e.line(50.5, 8, 50.875, 12)

# 6 and 69: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((6.875, 12, 8), (69.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 12: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(12.75, 0, 12.9375, 4)
# 27-41: sustain the flicks over the ground notes on the other side.
# Land on the next hit for that hand.
for m, x, y in ((27.5, 12, 12), (31.5, 8, 8), (35.5, 0, 0), (39.25, 1, 3), (39.5, 12, 8),
                (40.25, 11, 9), (40.5, 0, 4), (41.125, 0, 4)):
    e.line(m, x, m+0.125, y)
# 41: alternate the flicks, starting on the right. Leave the ground
# notes to the opposite hand.
for m, x, y in ((41.25, 12, 8), (41.375, 0, 4), (41.5, 12, 8)):
    e.line(m, x, m+0.125, y)
save(e, 123, 28)
