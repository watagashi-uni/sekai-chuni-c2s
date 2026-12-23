"""Dear MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 18 and 43: loops side by side, the hands in turn. Drawn edge to edge
# they would be read as one strip: the tails end a key short of the
# other hand's head.
e.long(18.1875, 5, end=True).points[-1] = (e.t(18.1875), 4, 3, True)
e.long(18.375, 9, end=True).points[-1] = (e.t(18.375), 9, 3, True)
e.long(43, 9, end=True).points[-1] = (e.t(43), 9, 2, True)

# 72.625: both hands slide on along the traces and wait there.
for x, path in ((6, (3, 0, 0)), (13, (9, 7, 7))):
    e.carry(72.625, x, *zip((72.6875, 72.75, 72.875), path))
# 75.875: from the tap over one trace into the shaking strip.
e.carry(75.875, 8, (75.9375, 9), (76, 12))

# 76.75: two gold keys, each with a sweep into the middle, right hand
# then left. The draft made one strip of both.
e.drop(76.75, 13); e.cut(76.875, 2)
e.slide((76.75, 11, 5), (76.875, 6, 5), ex=True)
e.slide((76.875, 0, 5), (77, 5, 6), ex=True)

# 3, 6 and 10: a flick outwards while the other hand slides, and
# two thirds of a second until that side's next key.
e.line(3.875, 2, 4.25, 2); e.line(6.375, 2, 6.75, 2); e.line(10.375, 13, 10.75, 13)
# 8 and 12 (mirrored): both up, nothing on the half beat, both down.
e.line(8, 2, 8.25, 8); e.line(8, 13, 8.25, 13)
e.line(12, 2, 12.25, 2); e.line(12, 13, 12.25, 6)
save(e, 390, 28)
