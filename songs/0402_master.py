"""エンヴィーベイビー MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 29, 33: both hands run from the outer taps over two traces into the
# holds of the middle, which have no strike; 69, 73: from the middle out.
D = 1/48
for m in (29.875, 33.875):
    e.carry(m, 1, (m+D, 1), (m+2*D, 3), (m+3*D, 4)); e.carry(m, 13, (m+D, 11), (m+2*D, 9), (m+3*D, 8))
for m in (69.875, 73.875):
    e.carry(m, 5, (m+D, 3), (m+2*D, 1), (m+3*D, 0)); e.carry(m, 9, (m+D, 9), (m+2*D, 11), (m+3*D, 12))

# 26, 53, 57, 66: one hand brings the strip to the middle, the other
# strikes beside it and takes it on, and the first one taps on its own side
# meanwhile. Edge to edge the two would be read as one strip: the first
# ends a key short.
for m, x, y in ((26.5, 5, 4), (53.25, 5, 4), (53.75, 5, 4), (57.25, 9, 9), (57.75, 9, 9), (66.5, 9, 9)):
    e.long(m, x, end=True).points[-1] = (e.t(m), y, 3, True)

# 5, 9, 45, 49: the outer hand is flicked off its curve and comes back
# half a bar later under the sweep. 59: both up, both down on 60.
e.line(5.875, 1, 6.375, 2); e.line(9.875, 13, 10.375, 13)
e.line(45.875, 1, 46.375, 2); e.line(49.875, 13, 50.375, 13)
e.line(59.75, 1, 60.125, 5); e.line(59.75, 8, 60.125, 9)

# 22-26 and 62-66: sustain the slide releases over the long notes on
# the other side. Land on the next slide for that hand.
for m, x, y in ((22.25, 12, 12), (22.75, 12, 8), (26.25, 12, 8), (62.25, 0, 0), (62.75, 0, 0),
                (66.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 36 and 76: alternate the flicks over the rests, starting on the left.
for m, x in ((36.5, 0), (76.5, 8)):
    e.line(m, x, m+0.25, x)
# 37 and 77: alternate the hold releases over the rests, starting on
# the right.
for m, x in ((37, 8), (77, 0)):
    e.line(m, x, m+0.25, x)
# 67: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(67, 0, 67.375, 4)
save(e, 402, 28)
