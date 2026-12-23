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
save(e, 402, 28)
